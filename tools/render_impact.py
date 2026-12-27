"""Renders assets/impact.png: the impact infographic in the portfolio theme (one pink-to-purple palette, DM Sans numbers, Space Mono labels).
Headline results are rings, percentages are bars, counts are big plain numbers, open source is a ribbon. Every number is from the resume or master doc.
Needs playwright (Chromium) and internet for Google Fonts."""
import pathlib

from playwright.sync_api import sync_playwright

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "impact.png"
C = 2 * 3.14159265 * 58

RINGS = [(80, "80%", "faster API responses", "Schlumberger, .NET + MongoDB"), (87, "87%", "RL algorithm accuracy", "DQN, PPO, A2C from behavior alone"), (85, "85%", "fewer bottlenecks", "iSchoolConnect Streamlit tool")]
BARS = [(30, "+30%", "session retention", "wellness chatbot (AYU), latency also down 40%"), (18, "+18%", "recommendation accuracy", "student profile features"),
        (26, "26%", "shorter makespan", "multi-agent RL GPU scheduler"), (78, "78%", "signature retention", "after quantization (SDXL, Llama)")]
COUNTS = [("327,000+", "records migrated", "zero downtime, zero data loss"), ("25k+", "daily AI conversations", "wellness chatbot at AYU"), ("80+", "APIs owned", "6 engineers mentored"), ("50+", "consumers unblocked", "one reusable gateway fix"),
          ("100+", "patrons a week", "EXP Makerspace supervisor"), ("50+", "graduate students", "CS6120 NLP teaching assistant"), ("8+", "equipment categories", "3D printers, laser cutters, the Riso"), ("3+ years", "in production", "ML and backend engineering")]


def ring(pct, big, label, note):
    return f'''<div class="ring"><svg viewBox="0 0 140 140" width="150" height="150"><defs><linearGradient id="g{pct}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f9a8d4"/><stop offset="1" stop-color="#c084fc"/></linearGradient></defs>
<circle cx="70" cy="70" r="58" fill="none" stroke="#1d1729" stroke-width="12"/>
<circle cx="70" cy="70" r="58" fill="none" stroke="url(#g{pct})" stroke-width="12" stroke-linecap="round" stroke-dasharray="{C * pct / 100:.1f} {C:.1f}" transform="rotate(-90 70 70)"/>
<text x="70" y="82" text-anchor="middle" font-family="DM Sans" font-weight="700" font-size="38" fill="#fff" letter-spacing="-1">{big}</text></svg>
<div class="rl">{label}</div><div class="rn">{note}</div></div>'''


def bar(pct, big, label, note):
    return f'<div class="bar"><div class="bn">{big}</div><div class="bm"><div class="bt"><b>{label}</b><span>{note}</span></div><div class="track"><i style="width:{pct}%"></i></div></div></div>'


html = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Space+Mono:wght@400;700&display=block"><style>'
html += """html,body{margin:0;background:#0d1117}
#board{width:900px;box-sizing:border-box;padding:18px 14px 14px;background:#0d1117;font-family:'DM Sans',sans-serif;color:#f5e6f8}
.rings{display:flex;justify-content:space-around;padding:6px 0 4px}
.ring{width:270px;text-align:center}.ring svg{filter:drop-shadow(0 0 14px rgba(192,132,252,.35))}
.rl{margin-top:8px;font-weight:700;font-size:18px;color:#fff}.rn{margin-top:4px;font:400 11px 'Space Mono',monospace;color:#9878b0}
.sub{margin:34px 0 14px;font:700 11px 'Space Mono',monospace;letter-spacing:.3em;color:#9878b0;display:flex;align-items:center;gap:14px}.sub:after{content:"";flex:1;height:1px;background:rgba(245,230,248,.12)}
.bars{display:grid;grid-template-columns:1fr 1fr;gap:18px 40px}
.bar{display:flex;align-items:center;gap:16px}.bn{width:92px;font-weight:700;font-size:34px;letter-spacing:-1px;background:linear-gradient(90deg,#f9a8d4,#c084fc);-webkit-background-clip:text;color:transparent}
.bm{flex:1}.bt{display:flex;flex-direction:column;gap:2px;margin-bottom:7px}.bt b{font-weight:500;font-size:15px;color:#fff}.bt span{font:400 10.5px 'Space Mono',monospace;color:#9878b0}
.track{height:8px;border-radius:5px;background:#1d1729;overflow:hidden}.track i{display:block;height:100%;border-radius:5px;background:linear-gradient(90deg,#f9a8d4,#c084fc)}
.counts{display:grid;grid-template-columns:repeat(4,1fr);row-gap:28px}
.cnt{padding:0 16px;border-left:1px solid rgba(245,230,248,.12)}.cnt:nth-child(4n+1){border-left:none;padding-left:4px}
.cn{font-weight:700;font-size:40px;letter-spacing:-1.5px;line-height:1.05;display:inline-block;padding-right:6px;background:linear-gradient(90deg,#f9a8d4,#c084fc);-webkit-background-clip:text;color:transparent}
.cl{margin-top:4px;font-weight:500;font-size:14px;color:#fff}.cs{margin-top:3px;font:400 10.5px 'Space Mono',monospace;color:#9878b0;line-height:1.4}
.ribbon{display:flex;gap:12px;margin-top:6px}.pill{flex:1;border:1px solid rgba(249,168,212,.35);border-radius:6px;padding:14px 16px;background:linear-gradient(120deg,rgba(249,168,212,.10),rgba(192,132,252,.06))}
.pill b{display:block;font-weight:700;font-size:20px;color:#fff;letter-spacing:-.3px}.pill span{display:block;margin-top:4px;font:400 10.5px 'Space Mono',monospace;color:#c9a7e6}
"""
html += '</style><div id="board"><div class="rings">' + "".join(ring(*r) for r in RINGS) + '</div>'
html += '<div class="sub">MOVED THE NEEDLE</div><div class="bars">' + "".join(bar(*b) for b in BARS) + '</div>'
html += '<div class="sub">AT SCALE</div><div class="counts">' + "".join(f'<div class="cnt"><div class="cn">{n}</div><div class="cl">{l}</div><div class="cs">{s}</div></div>' for n, l, s in COUNTS) + '</div>'
html += '<div class="sub">OPEN SOURCE</div><div class="ribbon"><div class="pill"><b>30,000+ downloads</b><span>streamlit-login-auth-ui on PyPI</span></div><div class="pill"><b>Published in IEEE</b><span>research on the Algorithm Visualizer</span></div><div class="pill"><b>Streamlit acknowledged it</b><span>acknowledged by the Streamlit team</span></div></div></div>'

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={"width": 900, "height": 800}, device_scale_factor=2)
    page.set_content(html)
    page.wait_for_timeout(1800)
    page.evaluate("document.fonts.ready")
    page.locator("#board").screenshot(path=str(OUT))
    b.close()
print("wrote", OUT, OUT.stat().st_size // 1024, "KB")
