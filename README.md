# photo-deco (lite)

A lightweight distribution of the Claude Code skill that builds a four-cut photo booth web page as a single HTML file.
The page takes several shots in a row with the camera and combines them into one PNG decorated with a frame and stickers. People can then email it, save it to Google Drive or save it to their device. Claude starts from a template and only fills in the settings. Photos are made on the device, and there is no server.

![Template preview](assets/booth-preview.png)

## Layout

```text
photo-deco-lite/         repository root = skill folder
├─ SKILL.md              the steps Claude follows and what it checks
├─ assets/booth.html     photo booth template (screens, camera, compositing and saving are all in here)
├─ references/설정.md    explains each setting in booth-config, with examples
└─ scripts/inline.py     makes one file with the pictures in assets/ embedded as data URLs
```

Place this folder in your skills folder (for example, `~/.claude/skills/photo-deco`), and Claude Code will use it for requests like "네컷 포토부스 만들어줘" ("Make me a four-cut photo booth").

## Requirements

- Python 3.9 or later (`python3`) — only `scripts/inline.py` uses it, and it uses only the standard library

## Usage

In Claude Code: "겨울 행사용 네컷 포토부스 만들어줘. 이름은 메리네컷, 그림은 ./재료/assets 에 있어" ("Make a four-cut photo booth for a winter event. Call it 메리네컷. The pictures are in ./재료/assets")

Claude copies the template to `부스/index.html`, fills in the settings, `:root` colors and sticker lines, checks the result against the checklist in SKILL.md, then makes one file with the pictures embedded.

```bash
python3 ~/.claude/skills/photo-deco/scripts/inline.py 부스/index.html   # → 부스/index-한파일.html
```
