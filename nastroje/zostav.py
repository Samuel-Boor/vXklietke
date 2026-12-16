"""Zostaví offline verziu hry.

Použitie:  python3 nastroje/zostav.py CESTA/K/index.html

Zoberie hru (jeden HTML súbor), nahradí Google Fonts lokálnym písmom,
pridá manifest, ikonu a service worker a uloží ju ako index.html v koreni repa.
Do sw.js vpíše novú verziu, aby si iPhone po aktualizácii stiahol novú hru.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FONT_CSS = """<style>
@font-face{font-family:'Baloo 2';font-style:normal;font-weight:400 800;font-display:swap;src:url(fonts/baloo2-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:'Baloo 2';font-style:normal;font-weight:400 800;font-display:swap;src:url(fonts/baloo2-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
</style>"""

PWA_HEAD = """<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" href="icons/icon-192.png">
<meta name="apple-mobile-web-app-status-bar-style" content="black">"""

SW_REGISTER = """<script>
if('serviceWorker' in navigator){addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));}
</script>"""

CACHED = ["./", "index.html", "manifest.webmanifest", "icons/apple-touch-icon.png",
          "icons/icon-192.png", "icons/icon-512.png",
          "fonts/baloo2-latin.woff2", "fonts/baloo2-latin-ext.woff2"]


def build(src: Path) -> None:
    html = src.read_text(encoding="utf-8")
    # Google Fonts preč (offline by nefungovali), namiesto nich lokálne písmo
    html = re.sub(r'<link[^>]+fonts\.googleapis\.com[^>]*>\s*', "", html)
    html = re.sub(r'<meta name="claude:[^"]*"[^>]*>\s*', "", html)
    if "manifest.webmanifest" not in html:
        html = html.replace("</head>", PWA_HEAD + "\n" + FONT_CSS + "\n</head>", 1)
    if "serviceWorker" not in html:
        html = html.replace("</body>", SW_REGISTER + "\n</body>", 1)
    if re.search(r'https?://(?!www\.w3\.org)', html):
        print("POZOR: hra stále odkazuje na internet:",
              sorted(set(re.findall(r'https?://[^\s"\')]+', html))))
    (ROOT / "index.html").write_text(html, encoding="utf-8")

    h = hashlib.sha256()
    for f in CACHED[1:]:
        h.update((ROOT / f).read_bytes())
    version = h.hexdigest()[:10]
    sw = (ROOT / "nastroje" / "sw.template.js").read_text(encoding="utf-8")
    sw = sw.replace("__VERSION__", version).replace("__FILES__", repr(CACHED).replace("'", '"'))
    (ROOT / "sw.js").write_text(sw, encoding="utf-8")
    print("Hotovo, verzia", version)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    build(Path(sys.argv[1]))
