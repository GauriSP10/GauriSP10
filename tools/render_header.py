"""Plays assets/header.lottie.json with lottie-web in headless Chromium, frame by frame, puts the intro text over it, and writes assets/header.gif.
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

PAGE = f"""<!doctype html><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;700&family=Space+Mono:wght@400;700&display=block">
<style>
html,body{{margin:0;background:#100c18}}
#stage{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#100c18;font-family:'DM Sans','Segoe UI',Helvetica,Arial,sans-serif}}
#anim{{position:absolute;inset:0}}
.t{{position:absolute;left:42px;margin:0}}
.hi{{top:14px;font-weight:700;font-size:62px;letter-spacing:-1px;line-height:1.1;color:#fff}}
.hi b{{background:linear-gradient(90deg,#f9a8d4,#c084fc);-webkit-background-clip:text;color:transparent}}
.role{{top:96px;font-family:'Space Mono',monospace;font-weight:700;font-size:24px;color:#f9a8d4}}
.tag{{top:136px;font-size:18px;color:#f5e6f8;opacity:.85}}
</style>
<div id="stage"><div id="anim"></div>
<h1 class="t hi">Hi, I'm <b>Gauri</b></h1>
<h2 class="t role">ML Engineer</h2>
<p class="t tag">I build intelligent systems; and occasionally break them to understand why.</p></div>
<script>{LOTTIE_JS.read_text(encoding="utf-8")}</script>
<script>window.anim = lottie.loadAnimation({{container: document.getElementById('anim'), renderer: 'svg', loop: false, autoplay: false, animationData: {json.dumps(DATA)}}});</script>"""

frames = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": W, "height": H})
    page.set_content(PAGE)
    page.wait_for_function("window.anim && window.anim.isLoaded")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(1500)
    for f in range(FRAMES):
        page.evaluate(f"window.anim.goToAndStop({f}, true)")
        png = page.locator("#stage").screenshot()
        frames.append(Image.open(io.BytesIO(png)).convert("RGB"))
    browser.close()

pal = frames[0].quantize(colors=64, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
out = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
target = ROOT / "assets" / "header.gif"
out[0].save(target, save_all=True, append_images=out[1:], duration=round(1000 / FPS), loop=0, optimize=True, disposal=1)
print("wrote", target, target.stat().st_size // 1024, "KB,", FRAMES, "frames")
