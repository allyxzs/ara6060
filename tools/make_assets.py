#!/usr/bin/env python3
"""Generate assets/print.png, assets/demo.gif and assets/logo.svg (PIL)."""
import json, os
from PIL import Image, ImageDraw, ImageFont
CFG = json.loads(open(os.path.join(os.path.dirname(__file__), "config.json")).read())
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
ACC, BG, CARD, MUT, INK = hx(CFG["palette"]), (11, 15, 20), (24, 30, 38), (167, 179, 192), (244, 246, 248)
def num(v): return ("%.2f" % v).rstrip("0").rstrip(".") if "." in "%.2f" % v else str(v)
def frame(W, H, frac):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im, "RGBA")
    for k in range(22):
        r = 40 + k * 30
        d.ellipse([W - r, -r // 2, W + r, r], outline=ACC + (24,))
    lay = CFG["layout"]; vals, outs = CFG["result"], CFG["outputs"]
    d.rounded_rectangle([36, 30, W - 36, 148], 26, fill=CARD)
    d.text((60, 46), "ARA %d - CRYSTAL" % CFG["n"], font=font(20, True), fill=ACC)
    d.text((60, 76), CFG["name"][:44], font=font(37, True), fill=INK)
    d.text((60, 122), CFG["function"][:80], font=font(19), fill=MUT)
    if lay in ("dial", "orbit"):
        cx, cy, R = W // 2, 322, 118
        d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=ACC, width=10)
        d.arc([cx - R, cy - R, cx + R, cy + R], -90, -90 + 300 * frac, fill=(255, 255, 255), width=6)
        d.text((cx, cy - 18), num(vals[0] * frac), font=font(52, True), fill=ACC, anchor="mm")
        d.text((cx, cy + 42), outs[0][:30], font=font(17), fill=MUT, anchor="mm")
        y0 = 470
    elif lay in ("rail", "split", "field"):
        d.rounded_rectangle([36, 170, 320, 560], 26, fill=CARD)
        for j, lab in enumerate(CFG["inputs"]):
            d.text((58, 196 + j * 92), lab[:27], font=font(16), fill=MUT)
            d.rounded_rectangle([58, 224 + j * 92, 298, 260 + j * 92], 12, outline=(70, 80, 92))
            d.text((70, 231 + j * 92), num(CFG["defaults"][j]), font=font(19, True), fill=INK)
        d.rounded_rectangle([344, 170, W - 36, 330], 26, fill=CARD)
        d.text((372, 194), outs[0], font=font(20), fill=MUT)
        d.text((372, 226), num(vals[0] * frac), font=font(76, True), fill=ACC)
        y0 = 354
    else:
        d.rounded_rectangle([36, 170, W - 36, 330], 26, fill=CARD)
        d.text((64, 194), outs[0], font=font(20), fill=MUT)
        d.text((64, 226), num(vals[0] * frac), font=font(78, True), fill=ACC)
        y0 = 354
    sx = 344 if lay in ("rail", "split", "field") else 36
    cw = (W - sx - 36 - 36) // 4
    mx = max(abs(v) for v in vals) or 1
    for j in range(4):
        x = sx + j * (cw + 12)
        d.rounded_rectangle([x, y0, x + cw, y0 + 130], 20, fill=CARD)
        d.text((x + 14, y0 + 13), outs[j][:23], font=font(15), fill=MUT)
        d.text((x + 14, y0 + 46), num(vals[j] * frac), font=font(29, True), fill=INK)
        d.rounded_rectangle([x + 14, y0 + 98, x + cw - 14, y0 + 108], 5, fill=(50, 58, 68))
        w = int((cw - 28) * min(abs(vals[j]) / mx, 1) * frac)
        d.rounded_rectangle([x + 14, y0 + 98, x + 14 + max(w, 4), y0 + 108], 5, fill=ACC)
    d.text((36, H - 38), "127.0.0.1:%d - EN/PT/ES - local-first" % CFG["port"], font=font(17), fill=MUT)
    return im
os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
frame(1200, 675, 1.0).resize((820, 460)).save(os.path.join(ROOT, "assets/print.png"))
frames = [frame(800, 450, 0.15 + 0.85 * k / 7).resize((640, 360)) for k in range(8)]
frames[0].save(os.path.join(ROOT, "assets/demo.gif"), save_all=True, append_images=frames[1:], duration=180, loop=0)
open(os.path.join(ROOT, "assets/logo.svg"), "w").write(CFG["logo_svg"])
print("assets ok", CFG["n"])
