"""Renders assets/impact.png: the impact board (portfolio theme: DM Sans numbers with the pink-to-purple gradient, Space Mono labels, tag-style accent colours),
with work, research, campus and open source results. Every number is from the resume or the master doc. Needs playwright (Chromium) and internet for Google Fonts."""
import pathlib

from playwright.sync_api import sync_playwright

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "impact.png"
P, V, G = "#f9a8d4", "#c084fc", "#86efac"  # portfolio pink, purple, green
HERO = [("80%", "faster API responses", "Schlumberger: .NET + MongoDB", P), ("327,000+", "records migrated", "zero downtime, zero data loss", V), ("25k+", "daily AI conversations", "wellness chatbot at AYU", G)]
GROUPS = [
    ("WORK", 5, [("80+", "APIs owned", "6 engineers mentored", P), ("+30%", "session retention", "AYU; latency cut 40%", V), ("50+", "consumers unblocked", "one reusable gateway fix", G),
                 ("85%", "fewer bottlenecks", "iSchoolConnect tool", P), ("+18%", "recommendation accuracy", "student profile features", V)]),
    ("RESEARCH", 3, [("87%", "RL agent accuracy", "DQN, PPO, A2C from behavior alone", P), ("26%", "shorter makespan", "multi-agent RL GPU scheduler", V), ("78%", "signature retention", "after quantization (SDXL, Llama)", G)]),
    ("CAMPUS", 3, [("100+", "patrons a week", "EXP Makerspace supervisor", P), ("50+", "graduate students", "CS6120 NLP teaching assistant", V), ("8+", "equipment categories", "3D printers, laser cutters, the Riso", G)]),
    ("OPEN SOURCE", 3, [("30,000+", "PyPI downloads", "Streamlit login and sign-up library", P), ("IEEE", "published research", "Algorithm Visualizer", V), ("Streamlit", "team acknowledged it", "my open-source auth library", G)]),
]


def card(num, label, note, color, cls=""):
    return f'<div class="card {cls}" style="--c:{color}"><div class="num">{num}</div><div class="lab">{label}</div><div class="note">{note}</div></div>'


html = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Space+Mono:wght@400;700&display=block"><style>'
html += """html,body{margin:0;background:#0d1117}
#board{width:900px;padding:6px 8px 10px;box-sizing:border-box;background:#0d1117;font-family:'DM Sans',sans-serif;color:#f5e6f8}
.label{font:700 12px 'Space Mono',monospace;letter-spacing:.3em;color:#9878b0;margin:22px 0 10px;display:flex;align-items:center;gap:14px}
.label:after{content:"";flex:1;height:1px;background:rgba(245,230,248,.12)}
.row{display:grid;gap:10px}
.card{position:relative;border:1px solid rgba(245,230,248,.12);border-radius:6px;padding:16px 16px 14px;background:linear-gradient(160deg,rgba(249,168,212,.07),rgba(192,132,252,.03) 60%,rgba(16,12,24,.2));overflow:hidden}
.card:before{content:"";position:absolute;left:0;top:0;width:100%;height:3px;background:var(--c);opacity:.9}
.num{font-weight:700;font-size:36px;letter-spacing:-1px;line-height:1.1;color:var(--c)}
.lab{margin-top:6px;font-weight:500;font-size:15px;color:#fff}
.note{margin-top:3px;font:400 11px 'Space Mono',monospace;color:#9878b0;line-height:1.4}
.hero .num{display:inline-block;padding-right:10px;font-size:56px;letter-spacing:-2px;background:linear-gradient(90deg,var(--c),#fff 160%);-webkit-background-clip:text;color:transparent}
.hero{padding:22px 20px 18px}.hero .lab{font-size:18px}
"""
html += '</style><div id="board">'
html += '<div class="row" style="grid-template-columns:repeat(3,1fr)">' + "".join(card(*c, cls="hero") for c in HERO) + "</div>"
for name, cols, cards in GROUPS:
    html += f'<div class="label">{name}</div><div class="row" style="grid-template-columns:repeat({cols},1fr)">' + "".join(card(*c) for c in cards) + "</div>"
html += "</div>"

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={"width": 900, "height": 800}, device_scale_factor=2)
    page.set_content(html)
    page.wait_for_timeout(1800)
    page.evaluate("document.fonts.ready")
    page.locator("#board").screenshot(path=str(OUT))
    b.close()
print("wrote", OUT, OUT.stat().st_size // 1024, "KB")
