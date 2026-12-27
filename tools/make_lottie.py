"""Writes assets/header.lottie.json: a friendly waving hand ("hello") on the right of the intro, plus a pink line that draws itself under the text.
Run `python tools/make_lottie.py`, then `python tools/render_header.py` to turn it into assets/header.gif (GitHub cannot play Lottie, so the README shows the GIF)."""
import json
import pathlib

W, H, FPS, FRAMES = 900, 210, 30, 120
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "header.lottie.json"
PINK, PURPLE = [0.976, 0.659, 0.831, 1], [0.753, 0.518, 0.988, 1]  # #f9a8d4, #c084fc
SKIN, SKIN2 = [0.988, 0.827, 0.302, 1], [0.961, 0.718, 0.2, 1]


def val(v):
    return {"a": 0, "k": v}


def tr(p=(0, 0), a=(0, 0), s=(100, 100), r=0, o=100):
    return {"ty": "tr", "p": val(list(p)), "a": val(list(a)), "s": val(list(s)), "r": r if isinstance(r, dict) else val(r), "o": val(o), "sk": val(0), "sa": val(0)}


def rect(w, h, x, y, rad, color):
    return {"ty": "gr", "nm": "part", "it": [{"ty": "rc", "d": 1, "s": val([w, h]), "p": val([x, y]), "r": val(rad)},
                                              {"ty": "fl", "c": val(color), "o": val(100), "r": 1}, tr()]}


def wave(times, degs):
    ks = []
    for i, (t, d) in enumerate(zip(times, degs)):
        e = {"t": t, "s": [d]}
        if i < len(times) - 1:
            e["i"] = {"x": [0.5], "y": [1]}
            e["o"] = {"x": [0.5], "y": [0]}
        ks.append(e)
    return {"a": 1, "k": ks}


def hand():
    # local coordinates: the wrist is the origin, the fingers point up (negative y)
    parts = [
        rect(12, 26, 19, -78, 6, SKIN),
        rect(12, 34, 6.5, -82, 6, SKIN),
        rect(12, 38, -6.5, -84, 6, SKIN),
        rect(12, 33, -19.5, -81, 6, SKIN),
        {"ty": "gr", "nm": "thumb", "it": [{"ty": "rc", "d": 1, "s": val([12, 30]), "p": val([0, 0]), "r": val(6)}, {"ty": "fl", "c": val(SKIN2), "o": val(100), "r": 1},
                                           tr(p=(-34, -30), r=-38)]},
        rect(56, 56, 0, -30, 16, SKIN),
        rect(64, 16, 0, 8, 6, PINK),
    ]
    rot = wave([0, 8, 22, 36, 50, 64, 78, 120], [0, -8, 22, -8, 22, -8, 0, 0])
    return {"ty": "gr", "nm": "hand", "it": parts + [tr(p=(790, 150), a=(0, 6), r=rot)]}


def bar(y, x, width, color, times, scales):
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
        {"ty": "tr", "p": val([x, y]), "a": val([0, 0]), "s": {"a": 1, "k": ks}, "r": val(0), "o": val(100), "sk": val(0), "sa": val(0)}]}


shapes = [hand(), bar(186, 42, 120, PINK, [0, 35, 85, 115, 120], [0, 100, 100, 0, 0]), bar(186, 172, 46, PURPLE, [10, 45, 85, 115, 120], [0, 100, 100, 0, 0])]
layer = {"ddd": 0, "ind": 1, "ty": 4, "nm": "hello", "sr": 1, "ks": {"o": val(100), "r": val(0), "p": val([0, 0, 0]), "a": val([0, 0, 0]), "s": val([100, 100, 100])},
         "ao": 0, "shapes": shapes, "ip": 0, "op": FRAMES, "st": 0, "bm": 0}
doc = {"v": "5.7.0", "fr": FPS, "ip": 0, "op": FRAMES, "w": W, "h": H, "nm": "Gauri header", "ddd": 0, "assets": [], "layers": [layer]}
OUT.parent.mkdir(exist_ok=True)
OUT.write_text(json.dumps(doc, separators=(",", ":")), encoding="utf-8")
print("wrote", OUT, OUT.stat().st_size, "bytes")
