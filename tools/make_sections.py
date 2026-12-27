"""Draws assets/sec-*.svg: section labels copied from the portfolio ("02  EXPERIENCE ----------"): pink mono number, muted lilac mono label, hairline."""
import pathlib

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
SECTIONS = [("about", "01", "ABOUT"), ("impact", "02", "IMPACT"), ("projects", "03", "PROJECTS"), ("toolbox", "04", "TOOLBOX"), ("contributions", "05", "CONTRIBUTIONS"), ("contact", "06", "LET'S TALK")]
W, CH, SP = 900, 8.0, 3.0
for key, num, label in SECTIONS:
    x2 = 8 + len(num) * (CH + SP) + 12
    x_line = x2 + len(label) * (CH + SP) + 14
    ASSETS.joinpath(f"sec-{key}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="34" viewBox="0 0 {W} 34" role="img" aria-label="{label.title()}">
<g font-family="'Space Mono',Consolas,'Courier New',monospace" font-size="13" letter-spacing="{SP}">
<text x="8" y="22" fill="#f9a8d4" font-weight="700">{num}</text><text x="{x2:.0f}" y="22" fill="#9878b0">{label.replace("'", "&#39;")}</text></g>
<line x1="{x_line:.0f}" y1="17" x2="{W}" y2="17" stroke="#f5e6f8" stroke-opacity=".12"/>
</svg>''', encoding="utf-8")
    print("wrote sec-" + key + ".svg")
