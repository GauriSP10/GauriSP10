"""Draws assets/btn-*.svg: icon-only contact buttons in the portfolio's style: a thin 4px-radius border, a muted lilac outline icon (Lucide), no glow."""
import pathlib
import re
import urllib.request

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
ICON = "https://cdn.jsdelivr.net/npm/lucide-static@0.294.0/icons/{}.svg"
BUTTONS = [("email", "Email", "mail"), ("linkedin", "LinkedIn", "linkedin"), ("portfolio", "Portfolio", "globe"), ("pypi", "PyPI", "package")]

for key, label, icon in BUTTONS:
    inner = re.search(r"<svg[^>]*>(.*)</svg>", urllib.request.urlopen(ICON.format(icon), timeout=30).read().decode(), re.S).group(1)
    ASSETS.joinpath(f"btn-{key}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="44" height="44" viewBox="-1 -1 44 44" role="img" aria-label="{label}">
<rect x="0.5" y="0.5" width="41" height="41" rx="4" fill="none" stroke="#f5e6f8" stroke-opacity=".16"/>
<g transform="translate(9 9)" fill="none" stroke="#c9a7e6" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{inner}</g>
</svg>''', encoding="utf-8")
    print("wrote btn-" + key + ".svg")
