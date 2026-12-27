"""Draws assets/contrib.svg: the last year of GitHub contributions in the portfolio's colours (dark purple cells, green accent #86efac).
Run by .github/workflows/graph.yml every day with GH_TOKEN set; needs only the standard library."""
import datetime as dt
import json
import os
import pathlib
import urllib.request

USER = os.environ.get("GH_USER", "GauriSP10")
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "contrib.svg"
LEVELS = {"NONE": "#1c1628", "FIRST_QUARTILE": "#2e5a49", "SECOND_QUARTILE": "#43906a", "THIRD_QUARTILE": "#62c98f", "FOURTH_QUARTILE": "#86efac"}
QUERY = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions
weeks{firstDay contributionDays{date contributionCount contributionLevel}}}}}}"""

req = urllib.request.Request("https://api.github.com/graphql", data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
                             headers={"Authorization": "bearer " + os.environ["GH_TOKEN"], "Content-Type": "application/json", "User-Agent": "profile-readme"})
cal = json.load(urllib.request.urlopen(req, timeout=60))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks, total = cal["weeks"], cal["totalContributions"]

CELL, GAP, LEFT, TOP = 11, 3, 34, 34
step = CELL + GAP
width, height = LEFT + len(weeks) * step + 10, TOP + 7 * step + 28
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{total} contributions in the last year">',
       '<style>text{font:11px "DM Sans","Segoe UI",Arial,sans-serif;fill:#9878b0}.t{fill:#f5e6f8;font-size:13px;font-weight:600}</style>',
       f'<text class="t" x="{LEFT}" y="16">{total:,} contributions in the last year</text>']
last_month = None
for i, w in enumerate(weeks):
    month = dt.date.fromisoformat(w["firstDay"]).strftime("%b")
    if month != last_month and (i == 0 or dt.date.fromisoformat(w["firstDay"]).day <= 7):
        out.append(f'<text x="{LEFT + i * step}" y="{TOP - 6}">{month}</text>')
        last_month = month
    for d in w["contributionDays"]:
        wd = (dt.date.fromisoformat(d["date"]).weekday() + 1) % 7  # Sunday = 0
        n = d["contributionCount"]
        out.append(f'<rect x="{LEFT + i * step}" y="{TOP + wd * step}" width="{CELL}" height="{CELL}" rx="2.5" fill="{LEVELS[d["contributionLevel"]]}"><title>{n} on {d["date"]}</title></rect>')
for wd, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
    out.append(f'<text x="0" y="{TOP + wd * step + 9}">{label}</text>')
lx = width - 10 - 5 * step - 60
out.append(f'<text x="{lx}" y="{height - 8}">Less</text>')
for k, c in enumerate(LEVELS.values()):
    out.append(f'<rect x="{lx + 30 + k * step}" y="{height - 18}" width="{CELL}" height="{CELL}" rx="2.5" fill="{c}"/>')
out.append(f'<text x="{lx + 34 + 5 * step}" y="{height - 8}">More</text></svg>')
OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(out), encoding="utf-8")
print("wrote", OUT, total, "contributions")
