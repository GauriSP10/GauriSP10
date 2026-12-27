"""Plays assets/header.lottie.json with lottie-web in headless Chromium, frame by frame, puts the name and role over it, and writes assets/header.gif.
Needs: playwright (with Chromium), Pillow, and a lottie-web build: set LOTTIE_JS to a lottie.min.js (default: the one in ../guesstimate/node_modules)."""
import io
import json
import os
import pathlib

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOTTIE_JS = pathlib.Path(os.environ.get("LOTTIE_JS") or ROOT.parent / "guesstimate" / "node_modules" / "lottie-web" / "build" / "player" / "lottie.min.js")
DATA = json.loads((ROOT / "assets" / "header.lottie.json").read_text(encoding="utf-8"))
FRAMES, FPS, W, H = DATA["op"], DATA["fr"], DATA["w"], DATA["h"]

PAGE = f"""<!doctype html><meta charset="utf-8"><style>
html,body{{margin:0;background:#0d1117}}
#stage{{position:relative;width:{W}px;height:{H}px;overflow:hidden;font-family:'Segoe UI',Helvetica,Arial,sans-serif;
 background:linear-gradient(135deg,#0d1117 0%,#1b1140 55%,#3b0f5c 100%)}}
#anim{{position:absolute;inset:0}}
.t{{position:absolute;left:60px;color:#fff}}
.name{{top:40px;font-weight:800;font-size:56px;background:linear-gradient(90deg,#fff,#c4b5fd);-webkit-background-clip:text;color:transparent}}
.role{{top:118px;font-weight:500;font-size:23px;color:#c4b5fd;left:62px}}
.tag{{top:156px;font-size:17px;color:#94a3b8;left:62px}}
</style>
<div id="stage"><div id="anim"></div>
<div class="t name">Hi, I'm Gauri</div>
<div class="t role">AI engineer &nbsp;·&nbsp; MS in AI @ Northeastern &nbsp;·&nbsp; Boston</div>
<div class="t tag">Production ML, backend systems and developer tools.</div></div>
<script>{LOTTIE_JS.read_text(encoding="utf-8")}</script>
<script>window.anim = lottie.loadAnimation({{container: document.getElementById('anim'), renderer: 'svg', loop: false, autoplay: false, animationData: {json.dumps(DATA)}}});</script>"""

frames = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": W, "height": H})
    page.set_content(PAGE)
    page.wait_for_function("window.anim && window.anim.isLoaded")
    for f in range(FRAMES):
        page.evaluate(f"window.anim.goToAndStop({f}, true)")
        png = page.locator("#stage").screenshot()
        frames.append(Image.open(io.BytesIO(png)).convert("RGB"))
    browser.close()

pal = frames[0].quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
out = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
target = ROOT / "assets" / "header.gif"
out[0].save(target, save_all=True, append_images=out[1:], duration=round(1000 / FPS), loop=0, optimize=True, disposal=1)
print("wrote", target, target.stat().st_size // 1024, "KB,", FRAMES, "frames")
