"""Puts the cards and fonts from src/ into one file, index.html. Run: python3 build.py"""
import base64
from pathlib import Path

root = Path(__file__).parent
src = root / "src"


def font(name):
    return base64.b64encode((src / "fonts" / f"{name}.woff2").read_bytes()).decode()


page = (src / "index.src.html").read_text(encoding="utf-8")
for mark, text in {
    "@@CONTENT@@": (src / "content.js").read_text(encoding="utf-8"),
    "@@CONTENT_FR@@": (src / "content.fr.js").read_text(encoding="utf-8"),
    "@@CONTENT_HOT@@": (src / "content.hot.js").read_text(encoding="utf-8"),
    "@@CONTENT_CULTURE@@": (src / "content.culture.js").read_text(encoding="utf-8"),
    "@@BC700@@": font("barlow-condensed-latin-700-normal"),
    "@@B500@@": font("barlow-latin-500-normal"),
    "@@B700@@": font("barlow-latin-700-normal"),
}.items():
    page = page.replace(mark, text)
(root / "index.html").write_text(page, encoding="utf-8")
