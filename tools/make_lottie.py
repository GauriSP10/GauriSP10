"""Writes assets/header.lottie.json: a plain, looping "hello" backdrop (soft twinkling stars in the portfolio's pink and lilac). No music, no waves.
Run `python tools/make_lottie.py`, then `python tools/render_header.py` to turn it into assets/header.gif (GitHub cannot play Lottie, so the README shows the GIF)."""
import json
import pathlib

W, H, FPS, FRAMES = 900, 150, 30, 90
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "header.lottie.json"
PINK, LILAC, PURPLE = [0.976, 0.659, 0.831, 1], [0.753, 0.518, 0.988, 1], [0.961, 0.902, 0.973, 1]  # #f9a8d4, #c084fc, #f5e6f8


def val(v):
    return {"a": 0, "k": v}


def star(x, y, size, color, shift):
    """A four-point star that twinkles (opacity and a little scale) once per loop; `shift` staggers the stars."""
    times = [0, 22, 45, 67, 90]
    base = [15, 100, 15, 70, 15]
    k = shift % 4
    op = base[k:4] + base[:k] + [base[k]]
    sc = [60 + v * 0.4 for v in op]

    def track(vals, dim):
        out = []
        for i, (t, v) in enumerate(zip(times, vals)):
            e = {"t": t, "s": [v] * dim}
            if i < 4:
                e["i"] = {"x": [0.5] * dim, "y": [1] * dim}
                e["o"] = {"x": [0.5] * dim, "y": [0] * dim}
            out.append(e)
        return {"a": 1, "k": out}

    r = size / 2
    pts = [[0, -r], [r * 0.2, -r * 0.2], [r, 0], [r * 0.2, r * 0.2], [0, r], [-r * 0.2, r * 0.2], [-r, 0], [-r * 0.2, -r * 0.2]]
    path = {"ty": "sh", "ks": val({"c": True, "v": pts, "i": [[0, 0]] * 8, "o": [[0, 0]] * 8})}
    return {"ty": "gr", "nm": "star", "it": [path, {"ty": "fl", "c": val(color), "o": val(100), "r": 1},
            {"ty": "tr", "p": val([x, y]), "a": val([0, 0]), "s": track(sc, 2), "r": val(0), "o": track(op, 1), "sk": val(0), "sa": val(0)}]}


stars = [star(700, 30, 22, PINK, 0), star(780, 95, 14, LILAC, 1), star(840, 40, 10, PURPLE, 2), star(640, 110, 12, LILAC, 3),
         star(530, 36, 9, PINK, 2), star(30, 120, 10, LILAC, 1), star(420, 118, 8, PURPLE, 0), star(860, 128, 9, PINK, 3)]
layer = {"ddd": 0, "ind": 1, "ty": 4, "nm": "stars", "sr": 1, "ks": {"o": val(100), "r": val(0), "p": val([0, 0, 0]), "a": val([0, 0, 0]), "s": val([100, 100, 100])},
         "ao": 0, "shapes": stars, "ip": 0, "op": FRAMES, "st": 0, "bm": 0}
doc = {"v": "5.7.0", "fr": FPS, "ip": 0, "op": FRAMES, "w": W, "h": H, "nm": "Gauri header", "ddd": 0, "assets": [], "layers": [layer]}
OUT.parent.mkdir(exist_ok=True)
OUT.write_text(json.dumps(doc, separators=(",", ":")), encoding="utf-8")
print("wrote", OUT, OUT.stat().st_size, "bytes")
