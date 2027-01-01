#!/usr/bin/env python3
"""Puts pictures, films or sounds side by side on one page, so the user can compare them before choosing on the board.

  show_choices.py OUT.html --title "Which crystal?" --choice "A: round" crystal-a.png --choice "B: sharp" crystal-b.png

The page holds the files themselves, so it opens anywhere and nothing is uploaded. A click makes a picture large.
"""
import argparse
import base64
import html
import mimetypes
import sys
from pathlib import Path

PAGE = """<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{title}</title>
<style>
:root {{ color-scheme: light dark; }}
body {{ margin: 24px; font: 15px/1.5 system-ui, sans-serif; background: light-dark(#fff, #1c1c1b); }}
h1 {{ font-size: 18px; font-weight: 500; margin: 0 0 20px; }}
main {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(min(240px, 100%), 1fr)); gap: 24px 20px; }}
figure {{ margin: 0; }}
figure.large {{ grid-column: 1 / -1; }}
figcaption {{ padding-top: 8px; font-weight: 500; }}
button {{ all: unset; display: block; width: 100%; cursor: zoom-in; }}
button:focus-visible {{ outline: 2px solid; outline-offset: 2px; }}
.large button {{ cursor: zoom-out; }}
img, video {{ display: block; width: 100%; max-height: 360px; object-fit: contain; }}
.large img, .large video {{ max-height: 85vh; }}
audio {{ width: 100%; }}
</style></head>
<body><h1>{title}</h1><main>
{choices}
</main><script>
for (const button of document.querySelectorAll('button')) {{
  button.addEventListener('click', () => {{
    const large = button.parentElement.classList.toggle('large');
    button.setAttribute('aria-expanded', large);
    if (large) button.parentElement.scrollIntoView({{ block: 'nearest' }});
  }});
}}
</script></body></html>
"""


def figure(label, name):
    path = Path(name)
    kind = mimetypes.guess_type(path.name)[0] or ""
    if not path.is_file():
        sys.exit(f"{name}: there is no such file.")
    if kind.split("/")[0] not in ("image", "video", "audio"):
        sys.exit(f"{name}: not a picture, film or sound.")
    source = f"data:{kind};base64,{base64.b64encode(path.read_bytes()).decode()}"
    label = html.escape(label)
    if kind.startswith("image"):
        show = f'<button type="button" aria-expanded="false"><img src="{source}" alt="{label}"></button>'
    elif kind.startswith("video"):
        show = f'<video src="{source}" controls loop muted playsinline aria-label="{label}"></video>'
    else:
        show = f'<audio src="{source}" controls aria-label="{label}"></audio>'
    return f"<figure>{show}<figcaption>{label}</figcaption></figure>"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("out")
    parser.add_argument("--title", required=True)
    parser.add_argument("--choice", nargs=2, action="append", required=True, metavar=("LABEL", "FILE"))
    args = parser.parse_args()
    page = PAGE.format(title=html.escape(args.title), choices="\n".join(figure(*choice) for choice in args.choice))
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(out.resolve())


if __name__ == "__main__":
    main()
