"""Draws assets/contrib.svg: the last year of GitHub contributions in the portfolio's colours (a dark purple to neon pink scale, with a soft glow on the busiest days) with the dog sitting on the grid.
Run by .github/workflows/graph.yml every day with GH_TOKEN set; needs only the standard library."""
import datetime as dt
import json
import os
import pathlib
import re
import urllib.request

USER = os.environ.get("GH_USER", "GauriSP10")
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "contrib.svg"
LEVELS = {"NONE": "#1c1628", "FIRST_QUARTILE": "#4a2a72", "SECOND_QUARTILE": "#8a4fd0", "THIRD_QUARTILE": "#c084fc", "FOURTH_QUARTILE": "#f9a8d4"}
QUERY = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions
weeks{firstDay contributionDays{date contributionCount contributionLevel}}}}}}"""

req = urllib.request.Request("https://api.github.com/graphql", data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
                             headers={"Authorization": "bearer " + os.environ["GH_TOKEN"], "Content-Type": "application/json", "User-Agent": "profile-readme"})
cal = json.load(urllib.request.urlopen(req, timeout=60))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks, total = cal["weeks"], cal["totalContributions"]

CELL, GAP, LEFT, TOP = 11, 3, 34, 112
step = CELL + GAP
width, height = LEFT + len(weeks) * step + 10, TOP + 7 * step + 28
dog = (pathlib.Path(__file__).resolve().parent.parent / "assets" / "dog.svg").read_text(encoding="utf-8")
dog_css = re.search(r"<style>(.*?)</style>", dog, re.S).group(1)
dog_body = dog.split("</style>", 1)[1].rsplit("</svg>", 1)[0]
DOG_SCALE = 0.62
dog_x, dog_y = width - 10 - 170 * DOG_SCALE - 6, TOP - 140 * DOG_SCALE - 3  # the dog's feet (y = 140 in its own drawing) rest on the grid
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{total} contributions in the last year">',
       f'<style>{dog_css}text{{font:11px "DM Sans","Segoe UI",Arial,sans-serif;fill:#9878b0}}.t{{fill:#f5e6f8;font-size:13px;font-weight:600}}.hot{{filter:url(#glow)}}</style><defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>',
       f'<text class="t" x="{LEFT}" y="16">{total:,} contributions in the last year</text>']
last_month = None
for i, w in enumerate(weeks):
    month = dt.date.fromisoformat(w["firstDay"]).strftime("%b")
    day1 = dt.date.fromisoformat(w["firstDay"]).day
    if month != last_month and (day1 <= 7 or (i == 0 and day1 <= 14)) and LEFT + i * step < width - 130:
        out.append(f'<text x="{LEFT + i * step}" y="{TOP - 6}">{month}</text>')
        last_month = month
    for d in w["contributionDays"]:
        wd = (dt.date.fromisoformat(d["date"]).weekday() + 1) % 7  # Sunday = 0
        n = d["contributionCount"]
        out.append(f'<rect x="{LEFT + i * step}" y="{TOP + wd * step}" width="{CELL}" height="{CELL}" rx="2.5" fill="{LEVELS[d["contributionLevel"]]}"{' class="hot"' if d["contributionLevel"] == "FOURTH_QUARTILE" else ""}><title>{n} on {d["date"]}</title></rect>')
for wd, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
    out.append(f'<text x="0" y="{TOP + wd * step + 9}">{label}</text>')
out.append(f'<g transform="translate({dog_x:.1f} {dog_y:.1f}) scale({DOG_SCALE})">{dog_body}</g>')
lx = width - 10 - 5 * step - 60
out.append(f'<text x="{lx}" y="{height - 8}">Less</text>')
for k, c in enumerate(LEVELS.values()):
    out.append(f'<rect x="{lx + 30 + k * step}" y="{height - 18}" width="{CELL}" height="{CELL}" rx="2.5" fill="{c}"/>')
out.append(f'<text x="{lx + 34 + 5 * step}" y="{height - 8}">More</text></svg>')
OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(out), encoding="utf-8")
print("wrote", OUT, total, "contributions")
