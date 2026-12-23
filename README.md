# photo-deco (lite)

네컷 포토부스 웹페이지(단일 HTML)를 만드는 Claude Code 스킬의 가벼운 배포판입니다.
카메라로 여러 컷을 자동 연속 촬영해 프레임·스티커로 꾸민 한 장(PNG)으로 모으고, 메일·구글 드라이브·기기 저장으로 받는 페이지를 틀에서 시작해 설정만 채웁니다. 사진은 기기 안에서 만들어지고 서버가 없습니다.

![틀 미리보기](assets/booth-preview.png)

## 구조

```text
photo-deco-lite/         저장소 루트 = 스킬 폴더
├─ SKILL.md              Claude 가 따르는 절차와 확인할 것
├─ assets/booth.html     포토부스 틀 (화면·카메라·합성·받기가 다 들어 있다)
├─ references/설정.md    설정(booth-config) 칸 설명과 예
└─ scripts/inline.py     assets/ 그림을 data URL 로 넣은 한 파일 만들기
```

이 폴더를 스킬 폴더(예: `~/.claude/skills/photo-deco`)에 두면 "네컷 포토부스 만들어줘" 같은 요청에 스킬이 쓰입니다.

## 요구사항

- Python 3.9 이상 (`python3`) — `scripts/inline.py`만 씁니다. 표준 라이브러리만 씁니다

## 사용 예

Claude Code 에서: "겨울 행사용 네컷 포토부스 만들어줘. 이름은 메리네컷, 그림은 ./재료/assets 에 있어"

Claude 는 틀을 `부스/index.html`로 옮기고, 설정·`:root` 색·스티커 줄을 채운 뒤 SKILL.md 의 "확인할 것"으로 살피고, 마지막에 그림을 넣은 한 파일을 만듭니다.

```bash
python3 ~/.claude/skills/photo-deco/scripts/inline.py 부스/index.html   # → 부스/index-한파일.html
```
