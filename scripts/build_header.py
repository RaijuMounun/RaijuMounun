"""Build header-dark.svg and header-light.svg from assets/header.template.svg.

GitHub shows README images through <img>, which cannot load web fonts, so the
font is embedded: a subset of JetBrains Mono (SIL Open Font License 1.1) that
holds only the glyphs the header uses, as base64 WOFF2. The committed SVGs were
built from the JetBrains Mono Nerd Font "Mono" build (same Latin glyphs as the
upstream release, https://github.com/JetBrains/JetBrainsMono).

Usage:
    pip install fonttools==4.69.1 brotli==1.2.1
    python scripts/build_header.py --regular <JetBrainsMono-Regular.ttf> --bold <JetBrainsMono-Bold.ttf>
"""

from __future__ import annotations

import argparse
import base64
import io
import re
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "assets" / "header.template.svg"

THEMES = {
    "dark": {
        "bg": "#282a36", "fg": "#f8f8f2", "muted": "#6272a4", "accent": "#bd93f9",
        "pink": "#ff79c6", "cyan": "#8be9fd", "grid_opacity": ".22",
    },
    "light": {
        "bg": "#fafafa", "fg": "#1f2330", "muted": "#6b7280", "accent": "#7c4dff",
        "pink": "#d63384", "cyan": "#0891b2", "grid_opacity": ".35",
    },
}


def visible_text(svg: str) -> str:
    """All characters drawn by <text> elements, which is what the subset needs."""
    texts = re.findall(r"<text\b[^>]*>(.*?)</text>", svg, flags=re.S)
    plain = re.sub(r"<[^>]+>", "", "".join(texts))
    return plain.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")


def woff2_subset(font_path: Path, chars: str) -> str:
    font = TTFont(font_path)
    options = subset.Options()
    options.flavor = "woff2"
    options.layout_features = ["kern"]  # no ligatures: keeps "C++" and "//" as typed
    options.name_IDs = [0, 13, 14]  # keep copyright, licence and licence URL (OFL 1.1)
    options.hinting = False
    subsetter = subset.Subsetter(options)
    subsetter.populate(text=chars)
    subsetter.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    return base64.b64encode(buf.getvalue()).decode("ascii")


def font_faces(regular: Path, bold: Path, chars: str) -> str:
    rules = []
    for path, weight in ((regular, 400), (bold, 700)):
        data = woff2_subset(path, chars)
        rules.append(
            f'@font-face {{ font-family: "JBM"; font-weight: {weight}; '
            f'src: url(data:font/woff2;base64,{data}) format("woff2"); }}'
        )
    return "\n      ".join(rules)


def render(template: str, faces: str, theme: dict[str, str]) -> str:
    out = template.replace("{{FONT_FACES}}", faces)
    for key, value in theme.items():
        out = out.replace("{{" + key + "}}", value)
    leftover = re.findall(r"\{\{\w+\}\}", out)
    if leftover:
        raise SystemExit(f"unfilled placeholders: {sorted(set(leftover))}")
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--regular", type=Path, required=True)
    parser.add_argument("--bold", type=Path, required=True)
    args = parser.parse_args()

    template = TEMPLATE.read_text(encoding="utf-8")
    faces = font_faces(args.regular, args.bold, visible_text(template))
    for name, theme in THEMES.items():
        target = ROOT / f"header-{name}.svg"
        target.write_text(render(template, faces, theme), encoding="utf-8", newline="\n")
        print(f"wrote {target.name} ({target.stat().st_size / 1024:.1f} KiB)")


if __name__ == "__main__":
    main()
