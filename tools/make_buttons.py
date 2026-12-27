"""Draws assets/btn-*.svg: contact buttons copied from the portfolio's "View Full Resume" button
(Space Mono, 11px, uppercase, wide letter-spacing, 4px radius, thin pink border) with a soft neon glow and a brand icon."""
import pathlib
import re
import urllib.request

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
ICONS = "https://cdn.jsdelivr.net/npm/simple-icons@11.14.0/icons/{}.svg"
BUTTONS = [("email", "EMAIL", "gmail"), ("linkedin", "LINKEDIN", "linkedin"), ("portfolio", "PORTFOLIO", "vercel"), ("pypi", "PYPI", "pypi")]

for key, label, icon in BUTTONS:
    path = re.search(r' d="([^"]+)"', urllib.request.urlopen(ICONS.format(icon), timeout=30).read().decode()).group(1)
    w = int(14 + 14 + 10 + len(label) * 8.8 + 14)
    ASSETS.joinpath(f"btn-{key}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w + 8}" height="42" viewBox="-4 -4 {w + 8} 42" role="img" aria-label="{label.title()}">
<defs><filter id="g" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<rect x="0.5" y="0.5" width="{w - 1}" height="33" rx="4" fill="#f9a8d4" fill-opacity=".06" stroke="#f9a8d4" stroke-opacity=".55" filter="url(#g)"/>
<g transform="translate(14 10) scale(.5833)" fill="#f9a8d4"><path d="{path}"/></g>
<text x="38" y="21" fill="#f5e6f8" font-family="'Space Mono',Consolas,monospace" font-size="11" letter-spacing="2.2">{label}</text>
</svg>''', encoding="utf-8")
    print("wrote btn-" + key + ".svg")
