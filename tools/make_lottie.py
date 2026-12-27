"""Writes assets/header.lottie.json: a looping banner animation (a spinning record and an equalizer) as a real Lottie file.
Run `python tools/make_lottie.py`, then `python tools/render_header.py` to turn it into assets/header.gif (GitHub cannot play Lottie, so the README shows the GIF)."""
import json
import math
import pathlib

W, H, FPS, FRAMES = 1000, 260, 30, 90
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "header.lottie.json"
COLORS = [(0.486, 0.227, 0.929), (0.133, 0.827, 0.933), (0.957, 0.447, 0.714), (0.655, 0.545, 0.980)]  # violet, cyan, pink, lavender


def val(v):
    return {"a": 0, "k": v}


def keyframes(values, times, ease=True):
    ks = []
    for i, (t, v) in enumerate(zip(times, values)):
        k = {"t": t, "s": v}
        if i < len(times) - 1 and ease:
            k["i"] = {"x": [0.667, 0.667], "y": [1, 1]}
            k["o"] = {"x": [0.333, 0.333], "y": [0, 0]}
        ks.append(k)
    return {"a": 1, "k": ks}


def bar(i, n):
    """One equalizer bar anchored at the bottom edge; its height is animated with a scale keyframe track that loops."""
    x = 24 + i * ((W - 48) / (n - 1))
    width = 15
    phase = i * 0.55
    times = [0, 15, 30, 45, 60, 75, 90]
    # heights (percent) from layered sines, so neighbours move differently but the loop closes exactly at frame 90
    pts = []
    for j, _t in enumerate(times):
        a = 2 * math.pi * j / 6
        h = 34 + 28 * math.sin(a * 1 + phase) + 18 * math.sin(a * 2 + phase * 1.7) + 10 * math.sin(a * 3 + phase * 0.6)
        pts.append(max(8, min(100, h)))
    pts[-1] = pts[0]
    r, g, b = COLORS[i % len(COLORS)]
    return {
        "ty": "gr", "nm": f"bar {i}",
        "it": [
            {"ty": "rc", "d": 1, "s": val([width, 64]), "p": val([0, -32]), "r": val(5), "nm": "rect"},
            {"ty": "fl", "c": val([r, g, b, 1]), "o": val(70), "r": 1, "nm": "fill"},
            {"ty": "tr", "p": val([x, H - 14]), "a": val([0, 0]), "s": keyframes([[100, p] for p in pts], times), "r": val(0), "o": val(100), "sk": val(0), "sa": val(0)},
        ],
    }


def record():
    cx, cy = 880, 112
    rot = {"a": 1, "k": [{"t": 0, "s": [0], "i": {"x": [1], "y": [1]}, "o": {"x": [0], "y": [0]}}, {"t": FRAMES, "s": [360]}]}
    def ring(size, color, op=100, stroke=0):
        return [{"ty": "el", "d": 1, "s": val([size, size]), "p": val([0, 0]), "nm": "ellipse"},
                {"ty": "fl", "c": val(color), "o": val(op), "r": 1}]
    return {
        "ty": "gr", "nm": "record",
        "it": [
            {"ty": "gr", "nm": "hole", "it": ring(8, [0.05, 0.07, 0.1, 1]) + [{"ty": "tr", "p": val([0, 0]), "a": val([0, 0]), "s": val([100, 100]), "r": val(0), "o": val(100), "sk": val(0), "sa": val(0)}]},
            {"ty": "gr", "nm": "shine", "it": [{"ty": "rc", "d": 1, "s": val([6, 54]), "p": val([0, -50]), "r": val(3)}, {"ty": "fl", "c": val([1, 1, 1, 1]), "o": val(30), "r": 1}, {"ty": "tr", "p": val([0, 0]), "a": val([0, 0]), "s": val([100, 100]), "r": val(0), "o": val(100), "sk": val(0), "sa": val(0)}]},
            {"ty": "gr", "nm": "label", "it": ring(46, list(COLORS[0]) + [1]) + [{"ty": "tr", "p": val([0, 0]), "a": val([0, 0]), "s": val([100, 100]), "r": val(0), "o": val(100), "sk": val(0), "sa": val(0)}]},
            {"ty": "gr", "nm": "groove2", "it": [{"ty": "el", "d": 1, "s": val([84, 84]), "p": val([0, 0])}, {"ty": "st", "c": val([0.2, 0.25, 0.33, 1]), "o": val(100), "w": val(2), "lc": 2, "lj": 2}, {"ty": "tr", "p": val([0, 0]), "a": val([0, 0]), "s": val([100, 100]), "r": val(0), "o": val(100), "sk": val(0), "sa": val(0)}]},
            {"ty": "gr", "nm": "groove1", "it": [{"ty": "el", "d": 1, "s": val([116, 116]), "p": val([0, 0])}, {"ty": "st", "c": val([0.2, 0.25, 0.33, 1]), "o": val(100), "w": val(2), "lc": 2, "lj": 2}, {"ty": "tr", "p": val([0, 0]), "a": val([0, 0]), "s": val([100, 100]), "r": val(0), "o": val(100), "sk": val(0), "sa": val(0)}]},
            {"ty": "gr", "nm": "disc", "it": ring(150, [0.067, 0.094, 0.153, 1]) + [{"ty": "tr", "p": val([0, 0]), "a": val([0, 0]), "s": val([100, 100]), "r": val(0), "o": val(100), "sk": val(0), "sa": val(0)}]},
            {"ty": "tr", "p": val([cx, cy]), "a": val([0, 0]), "s": val([100, 100]), "r": rot, "o": val(100), "sk": val(0), "sa": val(0)},
        ],
    }


def sparkle(x, y, delay, size):
    """A little star that twinkles once per loop."""
    times = [0, 22, 45, 67, 90]
    op = [10, 95, 10, 70, 10]
    op = op[-delay % 5:] + op[:-delay % 5] if delay else op
    return {
        "ty": "gr", "nm": "star",
        "it": [
            {"ty": "el", "d": 1, "s": val([size, size]), "p": val([0, 0])},
            {"ty": "fl", "c": val([1, 1, 1, 1]), "o": {"a": 1, "k": [{"t": t, "s": [v], "i": {"x": [0.5], "y": [1]}, "o": {"x": [0.5], "y": [0]}} if i < 4 else {"t": t, "s": [v]} for i, (t, v) in enumerate(zip(times, op))]}, "r": 1},
            {"ty": "tr", "p": val([x, y]), "a": val([0, 0]), "s": val([100, 100]), "r": val(0), "o": val(100), "sk": val(0), "sa": val(0)},
        ],
    }


shapes = [sparkle(80, 40, 0, 4), sparkle(210, 95, 1, 3), sparkle(430, 30, 2, 5), sparkle(660, 60, 3, 3), sparkle(780, 28, 4, 4), sparkle(940, 215, 2, 3)]
bars = [bar(i, 36) for i in range(36)]
layer = lambda name, items: {"ddd": 0, "ind": 1, "ty": 4, "nm": name, "sr": 1, "ks": {"o": val(100), "r": val(0), "p": val([0, 0, 0]), "a": val([0, 0, 0]), "s": val([100, 100, 100])}, "ao": 0, "shapes": items, "ip": 0, "op": FRAMES, "st": 0, "bm": 0}
doc = {"v": "5.7.0", "fr": FPS, "ip": 0, "op": FRAMES, "w": W, "h": H, "nm": "Gauri header: record and equalizer", "ddd": 0, "assets": [],
       "layers": [dict(layer("bars", bars), ind=2), dict(layer("record", [record()]), ind=1), dict(layer("stars", shapes), ind=3)]}
OUT.parent.mkdir(exist_ok=True)
OUT.write_text(json.dumps(doc, separators=(",", ":")), encoding="utf-8")
print("wrote", OUT, OUT.stat().st_size, "bytes")
