#!/usr/bin/env python3
"""Objective measurements for a chart image (palette, contrast, colour-vision and greyscale checks).

Standard library only. Image decoding uses, in order: Pillow (if installed), macOS `sips`,
ImageMagick (`magick` or `convert`). If none is available the script says what to install.

Usage:
    python3 analyze_image.py IMAGE [--sim-dir DIR]

Prints JSON to stdout. With --sim-dir, also writes greyscale.png, deuteranopia.png,
protanopia.png and tritanopia.png (downscaled to at most 1000 px on the long side) so the
reviewer can look at how the chart reads without colour.

The numbers describe pixels, not meaning: anti-aliasing, photos and gradients add noise.
Treat them as evidence to combine with looking at the image, not as verdicts.
"""
import argparse, colorsys, json, math, os, shutil, struct, subprocess, sys, tempfile, zlib
from collections import defaultdict

# ---------------------------------------------------------------- loading
def _parse_bmp(data):
    if data[:2] != b"BM":
        raise ValueError("not a BMP")
    off = struct.unpack_from("<I", data, 10)[0]
    hdr = struct.unpack_from("<I", data, 14)[0]
    w, h = struct.unpack_from("<ii", data, 18)
    bpp = struct.unpack_from("<H", data, 28)[0]
    comp = struct.unpack_from("<I", data, 30)[0]
    top_down = h < 0
    h = abs(h)
    masks = (0x00FF0000, 0x0000FF00, 0x000000FF)
    if comp == 3 and bpp in (16, 32):
        masks = struct.unpack_from("<III", data, 14 + hdr if hdr == 40 else 54)
    if bpp not in (24, 32) or comp not in (0, 3):
        raise ValueError("unsupported BMP (%s bpp, compression %s)" % (bpp, comp))
    bytes_pp = bpp // 8
    stride = (w * bytes_pp + 3) & ~3
    out = bytearray(w * h * 3)
    shifts = []
    for m in masks:
        s = 0
        while m and not (m >> s) & 1:
            s += 1
        shifts.append((m, s))
    for row in range(h):
        src_row = row if top_down else h - 1 - row
        base = off + src_row * stride
        dst = row * w * 3
        if bpp == 24:
            seg = data[base:base + w * 3]
            out[dst:dst + w * 3:3] = seg[2::3]
            out[dst + 1:dst + w * 3:3] = seg[1::3]
            out[dst + 2:dst + w * 3:3] = seg[0::3]
        else:
            for x in range(w):
                px = struct.unpack_from("<I", data, base + x * 4)[0]
                out[dst + x * 3] = (px & shifts[0][0]) >> shifts[0][1]
                out[dst + x * 3 + 1] = (px & shifts[1][0]) >> shifts[1][1]
                out[dst + x * 3 + 2] = (px & shifts[2][0]) >> shifts[2][1]
    return w, h, bytes(out)

def _parse_ppm(data):
    parts, i = [], 0
    while len(parts) < 4:
        while data[i:i + 1].isspace():
            i += 1
        if data[i:i + 1] == b"#":
            while data[i:i + 1] != b"\n":
                i += 1
            continue
        j = i
        while not data[j:j + 1].isspace():
            j += 1
        parts.append(data[i:j])
        i = j
    i += 1
    if parts[0] != b"P6" or int(parts[3]) != 255:
        raise ValueError("unsupported PPM")
    w, h = int(parts[1]), int(parts[2])
    return w, h, data[i:i + w * h * 3]

def load_rgb(path):
    """Return (width, height, rgb_bytes, loader_name)."""
    try:
        from PIL import Image  # type: ignore
        im = Image.open(path)
        if im.mode in ("RGBA", "LA", "P"):
            bg = Image.new("RGB", im.size, (255, 255, 255))
            im = im.convert("RGBA")
            bg.paste(im, mask=im.split()[3])
            im = bg
        else:
            im = im.convert("RGB")
        return im.size[0], im.size[1], im.tobytes(), "pillow"
    except ImportError:
        pass
    tmpdir = tempfile.mkdtemp()
    try:
        if shutil.which("sips"):
            out = os.path.join(tmpdir, "x.bmp")
            r = subprocess.run(["sips", "-s", "format", "bmp", path, "--out", out],
                               capture_output=True, text=True)
            if r.returncode == 0 and os.path.exists(out):
                w, h, rgb = _parse_bmp(open(out, "rb").read())
                return w, h, rgb, "sips"
        for exe in ("magick", "convert"):
            if shutil.which(exe):
                out = os.path.join(tmpdir, "x.ppm")
                cmd = [exe, path, "-background", "white", "-alpha", "remove", "-depth", "8", out]
                r = subprocess.run(cmd, capture_output=True, text=True)
                if r.returncode == 0 and os.path.exists(out):
                    w, h, rgb = _parse_ppm(open(out, "rb").read())
                    return w, h, rgb, exe
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)
    sys.exit("No image decoder found. Install Pillow (pip install pillow) or ImageMagick, or run on macOS (sips).")

def write_png(path, w, h, rgb):
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        raw += rgb[y * w * 3:(y + 1) * w * 3]
    def chunk(tag, body):
        c = struct.pack(">I", len(body)) + tag + body
        return c + struct.pack(">I", zlib.crc32(tag + body) & 0xFFFFFFFF)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 6)) + chunk(b"IEND", b"")
    open(path, "wb").write(png)

# ---------------------------------------------------------------- colour maths
_LIN = [((i / 255) / 12.92 if i / 255 <= 0.04045 else (((i / 255) + 0.055) / 1.055) ** 2.4) for i in range(256)]

def to_lin(c):
    return _LIN[c]

def from_lin(v):
    v = 0.0 if v < 0 else 1.0 if v > 1 else v
    return round(255 * (12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055))

def rel_lum(rgb):
    r, g, b = (to_lin(int(c)) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def contrast(a, b):
    la, lb = rel_lum(a), rel_lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)

def to_lab(rgb):
    r, g, b = (to_lin(int(c)) for c in rgb)
    x = (0.4124564 * r + 0.3575761 * g + 0.1804375 * b) / 0.95047
    y = 0.2126729 * r + 0.7151522 * g + 0.0721750 * b
    z = (0.0193339 * r + 0.1191920 * g + 0.9503041 * b) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = f(x), f(y), f(z)
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)

def delta_e(a, b):
    la, lb = to_lab(a), to_lab(b)
    return math.dist(la, lb)

# Machado, Oliveira & Fernandes (2009), severity 1.0, applied in linear RGB.
CVD = {
    "deuteranopia": ((0.367322, 0.860646, -0.227968), (0.280085, 0.672501, 0.047413), (-0.011820, 0.042940, 0.968881)),
    "protanopia": ((0.152286, 1.052583, -0.204868), (0.114503, 0.786281, 0.099216), (-0.003882, -0.048116, 1.051998)),
    "tritanopia": ((1.255528, -0.076749, -0.178779), (-0.078411, 0.930809, 0.147602), (0.004733, 0.691367, 0.303900)),
}

def sim_cvd(rgb, m):
    r, g, b = (to_lin(int(c)) for c in rgb)
    return tuple(from_lin(m[i][0] * r + m[i][1] * g + m[i][2] * b) for i in range(3))

def grey(rgb):
    y = rel_lum(rgb)
    v = from_lin(y)
    return (v, v, v)

def hex_(rgb):
    return "#%02x%02x%02x" % tuple(int(c) for c in rgb)

# ---------------------------------------------------------------- analysis
def sample(w, h, rgb, max_px=300000):
    step = max(1, int(math.sqrt(w * h / max_px)))
    px = []
    for y in range(0, h, step):
        row = y * w * 3
        for x in range(0, w, step):
            i = row + x * 3
            px.append((rgb[i], rgb[i + 1], rgb[i + 2]))
    return px, step

def cluster_colours(px, merge_dist=40):
    bins = defaultdict(lambda: [0, 0, 0, 0])
    for r, g, b in px:
        k = (r >> 3, g >> 3, b >> 3)
        e = bins[k]
        e[0] += 1; e[1] += r; e[2] += g; e[3] += b
    items = sorted(((e[0], (e[1] / e[0], e[2] / e[0], e[3] / e[0])) for e in bins.values()), reverse=True)
    clusters = []
    for n, c in items:
        for cl in clusters:
            if math.dist(cl["rgb"], c) <= merge_dist:
                tot = cl["n"] + n
                cl["rgb"] = tuple((cl["rgb"][i] * cl["n"] + c[i] * n) / tot for i in range(3))
                cl["n"] = tot
                break
        else:
            clusters.append({"n": n, "rgb": c})
    clusters.sort(key=lambda c: -c["n"])
    return clusters

def kind_of(rgb):
    r, g, b = (c / 255 for c in rgb)
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    if s < 0.18 or v < 0.12:
        return "neutral", None, s
    return "chromatic", round(h * 360), s

def analyse(path, sim_dir=None):
    w, h, rgb, loader = load_rgb(path)
    px, step = sample(w, h, rgb)
    clusters = cluster_colours(px)
    total = len(px)
    bg = clusters[0]
    bg_rgb = tuple(round(c) for c in bg["rgb"])
    nonbg = total - bg["n"]
    sig = []
    for cl in clusters[1:]:
        share = 100 * cl["n"] / nonbg if nonbg else 0
        if share < 1.0:
            continue
        c = tuple(round(v) for v in cl["rgb"])
        kind, hue, sat = kind_of(c)
        sig.append({"hex": hex_(c), "share_of_non_background_pct": round(share, 1), "kind": kind,
                    "hue_deg": hue, "contrast_vs_background": round(contrast(c, bg_rgb), 2), "_rgb": c})
    # merge chromatic hues within 25 degrees to count distinct hues
    hues = sorted(s["hue_deg"] for s in sig if s["kind"] == "chromatic")
    groups = []
    for hu in hues:
        if groups and hu - groups[-1][-1] <= 25:
            groups[-1].append(hu)
        else:
            groups.append([hu])
    flags = []
    if w < 600 or h < 350:
        flags.append("Small image (%dx%d): small text may be illegible; judge text size with caution." % (w, h))
    low = [s for s in sig if s["contrast_vs_background"] < 3.0]
    for s in low:
        flags.append("Low-contrast colour %s (%.2f:1 against the background, %.1f%% of the non-background pixels). Graphics that carry data need 3:1 and text 4.5:1; "
                     "an intentionally light context grey can be acceptable if its values are also labelled."
                     % (s["hex"], s["contrast_vs_background"], s["share_of_non_background_pct"]))
    reds = [s for s in sig if s["kind"] == "chromatic" and (s["hue_deg"] <= 20 or s["hue_deg"] >= 340) and colorsys.rgb_to_hsv(*(c / 255 for c in s["_rgb"]))[1] >= 0.35]
    greens = [s for s in sig if s["kind"] == "chromatic" and 80 <= s["hue_deg"] <= 160 and colorsys.rgb_to_hsv(*(c / 255 for c in s["_rgb"]))[1] >= 0.35]
    if reds and greens:
        flags.append("Red (%s) and green (%s) both appear as significant colours: check they are not the only good/bad signal (D11)."
                     % (", ".join(s["hex"] for s in reds), ", ".join(s["hex"] for s in greens)))
    # pairwise checks on significant colours that are not the background
    pair_findings = {"similar_in_normal_vision": [], "collapse_under_cvd": {k: [] for k in CVD}, "similar_in_greyscale": []}
    # compare only colours that plausibly encode data: chromatic ones, or large neutral areas (small neutrals are mostly text)
    cand = [s for s in sig if s["kind"] == "chromatic" or s["share_of_non_background_pct"] >= 3.0]
    for i in range(len(cand)):
        for j in range(i + 1, len(cand)):
            a, b = cand[i]["_rgb"], cand[j]["_rgb"]
            d0 = delta_e(a, b)
            tag = "%s vs %s" % (cand[i]["hex"], cand[j]["hex"])
            if d0 < 10:
                pair_findings["similar_in_normal_vision"].append(tag)
            for name, m in CVD.items():
                d1 = delta_e(sim_cvd(a, m), sim_cvd(b, m))
                if d0 >= 20 and d1 < 10:
                    pair_findings["collapse_under_cvd"][name].append(tag)
            lg = abs(to_lab(grey(a))[0] - to_lab(grey(b))[0])
            if d0 >= 10 and lg < 10:
                pair_findings["similar_in_greyscale"].append(tag)
    for name, lst in pair_findings["collapse_under_cvd"].items():
        if lst:
            flags.append("Under simulated %s these colour pairs become hard to tell apart: %s." % (name, "; ".join(lst[:6])))
    if pair_findings["similar_in_greyscale"]:
        flags.append("These colour pairs have almost the same lightness (indistinguishable in greyscale): %s." % "; ".join(pair_findings["similar_in_greyscale"][:6]))
    n_chromatic = len(groups)
    if n_chromatic > 5:
        flags.append("%d distinct chromatic hues are used (guide default: about 5 categorical colours per chart, D3)." % n_chromatic)
    # simulations
    sims = {}
    if sim_dir:
        os.makedirs(sim_dir, exist_ok=True)
        s2 = max(1, math.ceil(max(w, h) / 1000))
        sw, sh = w // s2, h // s2
        base = bytearray()
        for y in range(sh):
            row = y * s2 * w * 3
            for x in range(sw):
                i = row + x * s2 * 3
                base += rgb[i:i + 3]
        cache = {}
        def convert(fn):
            out = bytearray()
            for i in range(0, len(base), 3):
                k = (base[i], base[i + 1], base[i + 2])
                v = cache.get(k)
                if v is None:
                    v = fn(k); cache[k] = v
                out += bytes(v)
            return out
        for name, fn in (("greyscale", grey), *((n, (lambda k, m=m: sim_cvd(k, m))) for n, m in CVD.items())):
            cache.clear()
            p = os.path.join(sim_dir, name + ".png")
            write_png(p, sw, sh, convert(fn))
            sims[name] = p
    ext = os.path.splitext(path)[1].lower().lstrip(".")
    return {
        "file": os.path.abspath(path), "extension": ext, "bytes": os.path.getsize(path),
        "width_px": w, "height_px": h, "aspect_ratio": round(w / h, 2), "decoder": loader,
        "sampling_step": step,
        "background": {"hex": hex_(bg_rgb), "share_of_all_pixels_pct": round(100 * bg["n"] / total, 1)},
        "significant_colours": [{k: v for k, v in s.items() if k != "_rgb"} for s in sig[:14]],
        "counts": {"significant_colours": len(sig),
                   "chromatic_hues": n_chromatic,
                   "neutral_colours": sum(1 for s in sig if s["kind"] == "neutral")},
        "pair_findings": pair_findings,
        "flags": flags,
        "simulated_images": sims,
        "notes": ["Pixel statistics include anti-aliasing and any photos or gradients; use them alongside visual inspection."],
    }

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("image")
    ap.add_argument("--sim-dir", help="write greyscale and colour-vision simulation PNGs here")
    a = ap.parse_args()
    if not os.path.isfile(a.image):
        sys.exit("File not found: %s" % a.image)
    print(json.dumps(analyse(a.image, a.sim_dir), indent=2))

if __name__ == "__main__":
    main()
