"""Writes assets/header.lottie.json: a plain looping accent line that draws itself under the intro text (portfolio pink, #f9a8d4).
Run `python tools/make_lottie.py`, then `python tools/render_header.py` to turn it into assets/header.gif (GitHub cannot play Lottie, so the README shows the GIF)."""
import json
import pathlib

W, H, FPS, FRAMES = 900, 210, 30, 120
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "header.lottie.json"
PINK, PURPLE = [0.976, 0.659, 0.831, 1], [0.753, 0.518, 0.988, 1]  # #f9a8d4, #c084fc


def val(v):
    return {"a": 0, "k": v}


def bar(y, width, color, times, scales):
    """A rounded line anchored at its left end whose width grows from 0 to full and back, once per loop."""
    ks = []
    for i, (t, s) in enumerate(zip(times, scales)):
        e = {"t": t, "s": [s, 100]}
        if i < len(times) - 1:
            e["i"] = {"x": [0.4, 0.4], "y": [1, 1]}
            e["o"] = {"x": [0.6, 0.6], "y": [0, 0]}
        ks.append(e)
    return {"ty": "gr", "nm": "line", "it": [
        {"ty": "rc", "d": 1, "s": val([width, 4]), "p": val([width / 2, 0]), "r": val(2)},
        {"ty": "fl", "c": val(color), "o": val(100), "r": 1},
        {"ty": "tr", "p": val([42, y]), "a": val([0, 0]), "s": {"a": 1, "k": ks}, "r": val(0), "o": val(100), "sk": val(0), "sa": val(0)}]}


shapes = [bar(186, 120, PINK, [0, 35, 85, 115, 120], [0, 100, 100, 0, 0]), bar(186, 46, PURPLE, [10, 45, 85, 115, 120], [0, 100, 100, 0, 0])]
shapes[1]["it"][-1]["p"] = val([172, 186])
layer = {"ddd": 0, "ind": 1, "ty": 4, "nm": "line", "sr": 1, "ks": {"o": val(100), "r": val(0), "p": val([0, 0, 0]), "a": val([0, 0, 0]), "s": val([100, 100, 100])},
         "ao": 0, "shapes": shapes, "ip": 0, "op": FRAMES, "st": 0, "bm": 0}
doc = {"v": "5.7.0", "fr": FPS, "ip": 0, "op": FRAMES, "w": W, "h": H, "nm": "Gauri header", "ddd": 0, "assets": [], "layers": [layer]}
OUT.parent.mkdir(exist_ok=True)
OUT.write_text(json.dumps(doc, separators=(",", ":")), encoding="utf-8")
print("wrote", OUT, OUT.stat().st_size, "bytes")
