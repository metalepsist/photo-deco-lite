#!/usr/bin/env python3
"""photo-deco — 포토부스 페이지가 부르는 assets/ 그림을 data URL 로 넣은 한 파일을 만든다.

  python3 inline.py <폴더/index.html> [--out 파일]

원본은 그대로 두고 옆에 <이름>-한파일.html 을 쓴다. 이 파일 하나만 보내면 된다.
스크립트(설정 블록 포함)·주석 속 src= 는 그림 주소가 아니라 코드라 손대지 않는다.
페이지 폴더 밖이나 없는 그림을 부르면 아무것도 쓰지 않고 끝 코드 2로 멈춘다.
"""
from __future__ import annotations

import base64
import mimetypes
import re
import sys
from pathlib import Path

# 상대 경로로 부르는 그림 — src="assets/…", url(assets/…)
LOCAL_SRC_RE = re.compile(r"""(\b(?:src|poster)\s*=\s*)(["'])(?!data:|blob:|https?:|//|#|mailto:)([^"']+)\2""", re.I)
LOCAL_URL_RE = re.compile(r"""url\(\s*(["']?)(?!data:|blob:|https?:|//|#)([^"')]+)\1\s*\)""", re.I)
SKIP_RE = re.compile(r"(<script\b[^>]*>.*?</script\s*>|<!--.*?-->)", re.S | re.I)


def data_url(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or ("image/webp" if path.suffix.lower() == ".webp" else "application/octet-stream")
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def inline(site: Path, out: Path | None) -> int:
    if not site.is_file():
        print(f"멈춤: 파일을 못 찾았다: {site}", file=sys.stderr)
        return 2
    text = site.read_text("utf-8")
    base = site.parent.resolve()
    gone: list = []
    count = [0]

    def resolve(ref: str):
        p = (base / ref.split("#", 1)[0].split("?", 1)[0]).resolve()
        try:
            p.relative_to(base)
        except ValueError:
            gone.append(f"{ref} (페이지 폴더 밖)")
            return None
        if not p.is_file():
            gone.append(ref)
            return None
        return p

    def src(m):
        p = resolve(m.group(3))
        if p is None:
            return m.group(0)
        count[0] += 1
        return f"{m.group(1)}{m.group(2)}{data_url(p)}{m.group(2)}"

    def url(m):
        p = resolve(m.group(2))
        if p is None:
            return m.group(0)
        count[0] += 1
        return f'url("{data_url(p)}")'

    parts = SKIP_RE.split(text)
    new = "".join(part if i % 2 else LOCAL_URL_RE.sub(url, LOCAL_SRC_RE.sub(src, part)) for i, part in enumerate(parts))
    if gone:
        print("멈춤: 그림 파일을 못 찾아 아무것도 쓰지 않았다: " + ", ".join(gone[:5]), file=sys.stderr)
        return 2
    out = out or site.with_name(f"{site.stem}-한파일.html")
    if out.resolve() == site.resolve():
        print("멈춤: --out 이 원본과 같다 — 다른 이름으로 쓴다", file=sys.stderr)
        return 2
    out.write_text(new, "utf-8")
    print(f"만듦: {out} (그림 {count[0]}곳을 파일 안에 넣었다, {len(new.encode('utf-8')) // 1024}KB) — 이 파일 하나만 보내면 된다")
    return 0


def main(argv: list) -> int:
    if len(argv) == 1:
        return inline(Path(argv[0]), None)
    if len(argv) == 3 and argv[1] == "--out":
        return inline(Path(argv[0]), Path(argv[2]))
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
