"""Renders the two LottieFiles animations in assets/src (the waving owl and the happy dog) with lottie-web in headless Chromium, frame by frame,
and writes assets/header.gif (intro text + owl) and assets/dog.gif. GitHub cannot play Lottie, so the README shows these GIFs.
Needs: playwright (with Chromium), Pillow, and a lottie-web build: set LOTTIE_JS to a lottie.min.js (default: the one in ../guesstimate/node_modules)."""
import io
import json
import os
import pathlib

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "src"
LOTTIE_JS = pathlib.Path(os.environ.get("LOTTIE_JS") or ROOT.parent / "guesstimate" / "node_modules" / "lottie-web" / "build" / "player" / "lottie.min.js").read_text(encoding="utf-8")
BG = "#0d1117"  # GitHub's dark background, so the GIFs show no box
OWL, DOG = json.loads((SRC / "owl.json").read_text(encoding="utf-8")), json.loads((SRC / "dog.json").read_text(encoding="utf-8"))
W, H, FPS = 900, 210, 30
HEAD_FRAMES = 120


def page_for(body, scripts):
    return f"""<!doctype html><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;700&family=Space+Mono:wght@400;700&display=block">
<style>html,body{{margin:0;background:{BG}}}
#stage{{position:relative;overflow:hidden;background:{BG};font-family:'DM Sans','Segoe UI',Arial,sans-serif}}
.t{{position:absolute;left:42px;margin:0}}
.hi{{top:14px;font-weight:700;font-size:62px;letter-spacing:-1px;line-height:1.1;color:#fff}}
.hi b{{font-weight:700}}
.role{{top:96px;font-family:'Space Mono',monospace;font-weight:700;font-size:16px;letter-spacing:.22em;text-transform:uppercase;color:#f9a8d4}}
.tag{{top:132px;font-size:18px;color:#f5e6f8;opacity:.85}}
.lot{{position:absolute}}</style>{body}<script>{LOTTIE_JS}</script><script>{scripts}</script>"""


def gif(path, frames, fps):
    picks = [frames[i * len(frames) // 4] for i in range(4)]  # a palette built from several frames, so every colour of the animation is covered
    sheet = Image.new("RGB", (picks[0].width, picks[0].height * 4))
    for k, im in enumerate(picks):
        sheet.paste(im, (0, k * im.height))
    pal = sheet.quantize(colors=200, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    out = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    out[0].save(path, save_all=True, append_images=out[1:], duration=round(1000 / fps), loop=0, optimize=True, disposal=1)
    print("wrote", path, path.stat().st_size // 1024, "KB,", len(frames), "frames")


def load(name, data, box):
    return f"window.{name}=lottie.loadAnimation({{container:document.getElementById('{box}'),renderer:'svg',loop:false,autoplay:false,animationData:{json.dumps(data)}}});"


with sync_playwright() as p:
    browser = p.chromium.launch()
    # header: intro text and the waving owl on the right
    page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)  # 2x so the text stays sharp when GitHub scales the GIF
    body = f"""<div id="stage" style="width:{W}px;height:{H}px"><div class="lot" id="owl" style="right:40px;top:2px;width:206px;height:206px"></div>
<h1 class="t hi">Hi, I'm Gauri</h1><h2 class="t role">ML Engineer</h2><p class="t tag">I build intelligent systems; and occasionally break them to understand why.</p></div>"""
    page.set_content(page_for(body, load("owl", OWL, "owl")))
    page.wait_for_function("window.owl && window.owl.isLoaded")
    page.wait_for_timeout(1500)
    frames = []
    for f in range(HEAD_FRAMES):
        page.evaluate(f"window.owl.goToAndStop(({f}/{FPS}*{OWL['fr']}) % {OWL['op']}, true)")
        frames.append(Image.open(io.BytesIO(page.locator('#stage').screenshot())).convert("RGB"))
    gif(ROOT / "assets" / "header.gif", frames, FPS)
    # dog: render large, then crop to the drawing
    dw, dh = 960, 540
    page = browser.new_page(viewport={"width": dw, "height": dh})
    body = f'<div id="stage" style="width:{dw}px;height:{dh}px"><div class="lot" id="dog" style="inset:0"></div></div>'
    page.set_content(page_for(body, load("dog", DOG, "dog")))
    page.wait_for_function("window.dog && window.dog.isLoaded")
    n = int(DOG["op"])
    raw = []
    for f in range(0, n, 2):  # every other frame: 60 fps source, 30 fps GIF
        page.evaluate(f"window.dog.goToAndStop({f}, true)")
        raw.append(Image.open(io.BytesIO(page.locator('#stage').screenshot())).convert("RGB"))
    browser.close()

bg = Image.new("RGB", raw[0].size, BG)
from PIL import ImageChops
box = None
for im in raw:
    b = ImageChops.difference(im, bg).getbbox()
    if b:
        box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
print("dog box", box)
crop = [im.crop(box) for im in raw]
scale = 130 / crop[0].width
crop = [im.resize((130, round(im.height * scale)), Image.LANCZOS) for im in crop]
gif(ROOT / "assets" / "dog.gif", crop, 30)
