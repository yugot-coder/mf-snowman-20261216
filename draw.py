#!/usr/bin/env python3
"""Snowman ice-cream seller at the beach — procedural Pillow illustration.
Renders 3 composition variants at 2048 and downsamples to 1024."""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2  # supersample
W = 1024
INK = (38, 54, 84)
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def sc(v): return v * S
def box(b): return [sc(v) for v in b]
def pts(p): return [(sc(x), sc(y)) for x, y in p]

class C:
    def __init__(self):
        self.img = Image.new("RGB", (W*S, W*S), (180, 230, 250))
        self.d = ImageDraw.Draw(self.img, "RGBA")
    def ell(self, b, fill, outline=None, w=4):
        self.d.ellipse(box(b), fill=fill, outline=outline, width=int(sc(w)) if outline else 1)
    def circ(self, cx, cy, r, fill, outline=None, w=4):
        self.ell([cx-r, cy-r, cx+r, cy+r], fill, outline, w)
    def rr(self, b, rad, fill, outline=None, w=4):
        self.d.rounded_rectangle(box(b), radius=sc(rad), fill=fill, outline=outline,
                                 width=int(sc(w)) if outline else 1)
    def poly(self, p, fill, outline=None, w=4):
        self.d.polygon(pts(p), fill=fill)
        if outline:
            self.d.line(pts(p + [p[0]]), fill=outline, width=int(sc(w)), joint="curve")
    def line(self, p, fill, w=5):
        self.d.line(pts(p), fill=fill, width=int(sc(w)), joint="curve")
        for x, y in (p[0], p[-1]):
            self.circ(x, y, w/2, fill)
    def arc(self, b, a0, a1, fill, w=5):
        self.d.arc(box(b), a0, a1, fill=fill, width=int(sc(w)))
    def pieslice(self, b, a0, a1, fill, outline=None, w=4):
        self.d.pieslice(box(b), a0, a1, fill=fill, outline=outline,
                        width=int(sc(w)) if outline else 1)
    def text(self, xy, s, size, fill, anchor="mm", stroke=0, stroke_fill=None):
        f = ImageFont.truetype(FONT_B, int(sc(size)))
        self.d.text((sc(xy[0]), sc(xy[1])), s, font=f, fill=fill, anchor=anchor,
                    stroke_width=int(sc(stroke)), stroke_fill=stroke_fill)
    def blob(self, cx, cy, rx, ry, fill, outline=None, w=4, wobble=0.04, seed=1, sag=0.0):
        rnd = random.Random(seed)
        p = []
        for i in range(48):
            a = i / 48 * 2 * math.pi
            r = 1 + wobble * math.sin(a*3 + seed) + rnd.uniform(-0.012, 0.012)
            x = cx + rx * r * math.cos(a)
            y = cy + ry * r * math.sin(a) + (sag * max(0, math.sin(a))**2)
            p.append((x, y))
        self.poly(p, fill, outline, w)
    def shadow(self, b, alpha=60):
        layer = Image.new("RGBA", self.img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.ellipse(box(b), fill=(60, 60, 90, alpha))
        self.img.paste(Image.alpha_composite(self.img.convert("RGBA"),
                       layer.filter(ImageFilter.GaussianBlur(sc(10)))).convert("RGB"), (0, 0))
        self.d = ImageDraw.Draw(self.img, "RGBA")

def gradient(c, y0, y1, top, bot):
    for y in range(int(y0), int(y1)):
        t = (y - y0) / max(1, (y1 - y0))
        col = tuple(int(top[i] + (bot[i]-top[i]) * t) for i in range(3))
        c.d.line([(0, sc(y)), (sc(W), sc(y))], fill=col, width=S+1)

def cloud(c, cx, cy, s=1.0, alpha=235):
    col = (255, 255, 255, alpha)
    for dx, dy, r in [(-55, 8, 34), (-20, -12, 44), (22, -16, 50), (58, 6, 36), (0, 12, 42)]:
        c.circ(cx + dx*s, cy + dy*s, r*s, col)
    c.rr([cx-78*s, cy-2*s, cx+82*s, cy+30*s], 16*s, col)

def sun(c, cx, cy, r):
    for i in range(12):
        a = i / 12 * 2 * math.pi + 0.2
        x1, y1 = cx + (r+16)*math.cos(a), cy + (r+16)*math.sin(a)
        x2, y2 = cx + (r+52)*math.cos(a), cy + (r+52)*math.sin(a)
        c.line([(x1, y1), (x2, y2)], (255, 176, 32), 13)
    c.circ(cx, cy, r+10, (255, 214, 90, 120))
    c.circ(cx, cy, r, (255, 196, 46), (232, 140, 20), 5)
    # smug sun face — the antagonist
    c.arc([cx-r*0.55, cy-r*0.45, cx-r*0.08, cy-r*0.02], 200, 340, (150, 84, 10), 6)
    c.arc([cx+r*0.08, cy-r*0.45, cx+r*0.55, cy-r*0.02], 200, 340, (150, 84, 10), 6)
    c.arc([cx-r*0.34, cy-r*0.05, cx+r*0.34, cy+r*0.55], 15, 165, (150, 84, 10), 6)
    c.ell([cx-r*0.78, cy+r*0.02, cx-r*0.42, cy+r*0.30], (255, 150, 90, 170))
    c.ell([cx+r*0.42, cy+r*0.02, cx+r*0.78, cy+r*0.30], (255, 150, 90, 170))

def gull(c, x, y, s=1.0):
    c.arc([x-26*s, y-12*s, x, y+12*s], 200, 345, (70, 100, 130), 4.5*s)
    c.arc([x, y-12*s, x+26*s, y+12*s], 195, 340, (70, 100, 130), 4.5*s)

def palm(c, x, y, s=1.0, flip=1):
    # curved trunk
    trunk = [(x + flip*38*s*math.sin(t*1.2), y - 300*s*t) for t in [i/12 for i in range(13)]]
    for i in range(len(trunk)-1):
        wdt = (26 - 12*i/len(trunk)) * s
        c.line([trunk[i], trunk[i+1]], (150, 102, 62), wdt)
    tx, ty = trunk[-1]
    for ang in [-165, -125, -85, -45, -8, 28]:
        a = math.radians(ang if flip > 0 else 180-ang)
        p = []
        for i in range(13):
            t = i/12
            px = tx + math.cos(a)*190*s*t
            py = ty + math.sin(a)*120*s*t + 95*s*t*t
            p.append((px, py))
        c.line(p, (46, 160, 92), 13*s)
        c.line([(px, py-4*s) for px, py in p], (80, 196, 116), 6*s)
    c.circ(tx-16*s, ty+16*s, 17*s, (120, 82, 46), INK, 3)
    c.circ(tx+18*s, ty+20*s, 15*s, (138, 96, 54), INK, 3)

def umbrella(c, cx, cy, s=1.0, col1=(255, 99, 99), col2=(255, 244, 224)):
    c.line([(cx, cy), (cx+14*s, cy+190*s)], (120, 84, 52), 8*s)
    for i in range(6):
        a0 = 180 + i*30
        c.pieslice([cx-150*s, cy-95*s, cx+150*s, cy+95*s], a0, a0+30,
                   col1 if i % 2 == 0 else col2, INK, 3)
    for i in range(7):
        a = math.radians(180 + i*30)
        c.circ(cx + 150*s*math.cos(a), cy + 95*s*math.sin(a), 9*s,
               col1 if i % 2 else col2, INK, 2.5)
    c.circ(cx, cy-98*s, 9*s, col1, INK, 3)

def cone_icecream(c, x, y, s=1.0, flavors=((255, 138, 178), (255, 246, 220), (140, 230, 200)), drip=True):
    """Cone tip down; (x,y) = top scoop center."""
    # cone
    c.poly([(x-34*s, y+52*s), (x+34*s, y+52*s), (x, y+150*s)], (232, 168, 92), INK, 4)
    for i in range(-2, 3):
        c.line([(x+i*15*s-12*s, y+58*s), (x+i*6*s+14*s, y+118*s)], (196, 128, 60), 4*s)
        c.line([(x+i*15*s+12*s, y+58*s), (x+i*6*s-14*s, y+118*s)], (196, 128, 60), 4*s)
    c.rr([x-38*s, y+40*s, x+38*s, y+62*s], 10*s, (240, 182, 106), INK, 4)
    # scoops bottom->top
    c.blob(x, y+34*s, 42*s, 36*s, flavors[2], INK, 4, seed=7)
    c.blob(x-4*s, y-2*s, 40*s, 35*s, flavors[1], INK, 4, seed=11)
    c.blob(x+3*s, y-38*s, 38*s, 34*s, flavors[0], INK, 4, seed=13)
    # sprinkles
    rnd = random.Random(42)
    cols = [(255, 80, 110), (60, 180, 255), (255, 200, 40), (90, 220, 130), (180, 110, 255)]
    for i in range(16):
        sx, sy = x + rnd.uniform(-28, 28)*s, y - 38*s + rnd.uniform(-22, 22)*s
        c.line([(sx, sy), (sx+9*s, sy+4*s)], cols[i % 5], 5*s)
    c.circ(x+3*s, y-76*s, 11*s, (226, 40, 70), INK, 3.5)
    c.line([(x+6*s, y-84*s), (x+18*s, y-100*s)], (90, 140, 60), 4*s)
    if drip:
        # melting drip running down the cone
        c.poly([(x+26*s, y+18*s), (x+40*s, y+18*s), (x+36*s, y+78*s), (x+33*s, y+92*s),
                (x+29*s, y+78*s)], flavors[2], INK, 3)
        c.circ(x+33*s, y+96*s, 7*s, flavors[2], INK, 3)

def drip(c, x, y, s=1.0, col=(196, 232, 252)):
    c.poly([(x, y-22*s), (x+11*s, y+6*s), (x+8*s, y+18*s), (x-8*s, y+18*s), (x-11*s, y+6*s)],
           col, (110, 170, 215), 3)
    c.circ(x-3*s, y+6*s, 3.5*s, (255, 255, 255))

def cart(c, x, y, s=1.0, accent=(255, 99, 99), accent2=(46, 196, 182)):
    """Ice-cream cart; (x,y) = top-left of counter. Width ~450s, to y+330s."""
    wdt = 450*s
    # posts + awning
    for px in (x+18*s, x+wdt-18*s):
        c.line([(px, y-150*s), (px, y+10*s)], (120, 84, 52), 10*s)
    # awning canopy (striped, scalloped)
    ax0, ax1, ay = x-28*s, x+wdt+28*s, y-205*s
    n = 8
    for i in range(n):
        xa = ax0 + (ax1-ax0)*i/n; xb = ax0 + (ax1-ax0)*(i+1)/n
        c.poly([(xa, ay+38*s), (xb, ay+38*s), (xb-6*s, ay), (xa+6*s, ay)],
               accent if i % 2 == 0 else (255, 248, 235))
        c.pieslice([xa, ay+18*s, xb, ay+78*s], 0, 180,
                   accent if i % 2 == 0 else (255, 248, 235), INK, 3)
    c.line([(ax0, ay+38*s), (ax1, ay+38*s)], INK, 4)
    c.line([(ax0+8*s, ay), (ax1-8*s, ay)], INK, 4)
    # bunting under awning
    cols = [(255, 99, 99), (255, 200, 40), (46, 196, 182), (255, 138, 178), (120, 170, 255)]
    for i in range(9):
        bx = x + 30*s + i*(wdt-60*s)/8
        by = y - 128*s + 14*s*math.sin(i/8*math.pi)
        c.poly([(bx-17*s, by), (bx+17*s, by), (bx, by+34*s)], cols[i % 5], INK, 2.5)
    # body
    c.shadow([x+10*s, y+268*s, x+wdt-10*s, y+322*s], 70)
    c.rr([x, y, x+wdt, y+250*s], 22*s, (255, 251, 242), INK, 5)
    c.rr([x, y, x+wdt, y+58*s], 22*s, accent2, INK, 5)
    c.d.rectangle(box([x+3*s, y+34*s, x+wdt-3*s, y+58*s]), fill=accent2)
    # counter top
    c.rr([x-14*s, y-16*s, x+wdt+14*s, y+14*s], 12*s, (170, 116, 72), INK, 5)
    # flavor tubs on counter
    flavors = [(255, 138, 178), (150, 96, 60), (140, 230, 200)]
    for i, fl in enumerate(flavors):
        tx = x + 78*s + i*118*s
        c.rr([tx-52*s, y-52*s, tx+52*s, y-8*s], 10*s, (214, 228, 238), INK, 4)
        c.blob(tx, y-56*s, 50*s, 24*s, fl, INK, 4, seed=20+i)
        c.circ(tx-16*s, y-66*s, 6*s, (255, 255, 255, 200))
    # cone holder right side
    for i in range(3):
        cxp = x + wdt - 62*s + (i-1)*34*s
        c.poly([(cxp-15*s, y-58*s), (cxp+15*s, y-58*s), (cxp, y-6*s)], (232, 168, 92), INK, 3)
    # front sign: big cone icon + text
    sx, sy = x + 108*s, y + 150*s
    c.circ(sx, sy, 78*s, (255, 240, 200), accent, 6)
    cone_icecream(c, sx, sy-38*s, 0.62*s, drip=False)
    c.text((x + 292*s, y + 118*s), "ICE", 62*s, accent, stroke=1, stroke_fill=INK)
    c.text((x + 292*s, y + 182*s), "CREAM", 62*s, accent2, stroke=1, stroke_fill=INK)
    # menu dots row
    for i, fl in enumerate(flavors + [(255, 214, 90)]):
        c.circ(x + 218*s + i*48*s, y + 226*s, 15*s, fl, INK, 3)
    # wheels + handle
    for wx in (x+78*s, x+wdt-78*s):
        c.circ(wx, y+262*s, 40*s, (70, 80, 100), INK, 5)
        c.circ(wx, y+262*s, 24*s, (200, 214, 228))
        for a in range(0, 360, 60):
            c.line([(wx, y+262*s), (wx+22*s*math.cos(math.radians(a)),
                    y+262*s+22*s*math.sin(math.radians(a)))], (120, 135, 155), 5*s)
        c.circ(wx, y+262*s, 8*s, INK)
    pass

def draw_arms(c, cx, base_y, s=1.0):
    my = base_y - 322*s
    c.line([(cx-100*s, my-26*s), (cx-196*s, my-96*s), (cx-252*s, my-178*s)], (110, 74, 44), 13*s)
    for dx, dy in [(-16, -34), (10, -38), (30, -20)]:
        c.line([(cx-252*s, my-178*s), (cx-252*s+dx*s, my-178*s+dy*s)], (110, 74, 44), 8*s)
    c.line([(cx+100*s, my-26*s), (cx+192*s, my-84*s), (cx+228*s, my-188*s)], (110, 74, 44), 13*s)
    for dx, dy in [(-30, -22), (-6, -40), (20, -34)]:
        c.line([(cx+228*s, my-188*s), (cx+228*s+dx*s, my-188*s+dy*s)], (110, 74, 44), 8*s)
    return (cx-252*s, my-178*s)

def snowman(c, cx, base_y, s=1.0, accent=(255, 99, 99), badge="DAY 1", arms=True):
    """Snowman vendor. base_y = bottom of puddle. Height ~560s."""
    # puddle
    c.ell([cx-205*s, base_y-46*s, cx+215*s, base_y+16*s], (150, 214, 248), (96, 168, 220), 4)
    c.ell([cx-150*s, base_y-34*s, cx+120*s, base_y+2*s], (186, 232, 255))
    c.arc([cx-120*s, base_y-30*s, cx+60*s, base_y+6*s], 10, 170, (110, 190, 240), 4)
    c.arc([cx+30*s, base_y-24*s, cx+170*s, base_y+8*s], 10, 170, (110, 190, 240), 4)
    # body blobs (sagging = melting)
    by = base_y - 128*s   # bottom ball center
    my = base_y - 322*s   # middle
    hy = base_y - 478*s   # head
    c.blob(cx, by, 158*s, 128*s, (252, 254, 255), INK, 5, seed=3, sag=10*s)
    c.blob(cx, my, 122*s, 112*s, (255, 255, 255), INK, 5, seed=5, sag=6*s)
    # shading + highlights
    c.ell([cx+52*s, by-92*s, cx+148*s, by+96*s], (214, 236, 252, 130))
    c.ell([cx+40*s, my-84*s, cx+116*s, my+80*s], (214, 236, 252, 110))
    c.ell([cx-128*s, by-96*s, cx-52*s, by-30*s], (255, 255, 255, 220))
    # apron over middle+bottom
    apron = [(cx-76*s, my-34*s), (cx+76*s, my-34*s), (cx+108*s, by+44*s),
             (cx+60*s, by+62*s), (cx-60*s, by+62*s), (cx-108*s, by+44*s)]
    c.poly(apron, (255, 248, 235), INK, 5)
    for i in range(-3, 4):
        if i == 0: continue
        c.line([(cx+i*22*s, my-28*s), (cx+i*30*s, by+52*s)], accent, 9*s)
    c.line([(cx-76*s, my-34*s), (cx+76*s, my-34*s)], accent, 12*s)
    # pocket with spare cone
    c.rr([cx+22*s, by-8*s, cx+82*s, by+52*s], 10*s, (255, 255, 255), INK, 4)
    c.poly([(cx+36*s, by-12*s), (cx+68*s, by-12*s), (cx+52*s, by+30*s)], (232, 168, 92), INK, 3)
    c.blob(cx+52*s, by-20*s, 20*s, 16*s, (255, 138, 178), INK, 3, seed=31)
    # DAY 1 badge
    bx, byy = cx-72*s, my+22*s
    for a in range(0, 360, 30):
        c.circ(bx+34*s*math.cos(math.radians(a)), byy+34*s*math.sin(math.radians(a)), 11*s,
               (255, 200, 40), INK, 2.5)
    c.circ(bx, byy, 36*s, (255, 214, 64), INK, 4)
    c.text((bx, byy-11*s), "DAY", 21*s, (150, 84, 10))
    c.text((bx, byy+15*s), "1", 30*s, (150, 84, 10))
    # buttons above apron
    c.circ(cx, my-84*s, 9*s, INK)
    # bowtie
    c.poly([(cx, hy+92*s), (cx-44*s, hy+72*s), (cx-44*s, hy+114*s)], accent, INK, 4)
    c.poly([(cx, hy+92*s), (cx+44*s, hy+72*s), (cx+44*s, hy+114*s)], accent, INK, 4)
    c.circ(cx, hy+93*s, 13*s, (220, 60, 70), INK, 4)
    # arms (twigs) — left holds cone up, right thumbs-up wave
    if arms:
        draw_arms(c, cx, base_y, s)
    if False:
        c.line([(cx-104*s, my-30*s), (cx-196*s, my-96*s), (cx-252*s, my-178*s)], (110, 74, 44), 13*s)
    for dx, dy in [(-16, -34), (10, -38), (30, -20)]:
        c.line([(cx-252*s, my-178*s), (cx-252*s+dx*s, my-178*s+dy*s)], (110, 74, 44), 8*s)
    c.line([(cx+104*s, my-30*s), (cx+198*s, my-88*s), (cx+238*s, my-196*s)], (110, 74, 44), 13*s)
    for dx, dy in [(-30, -22), (-6, -40), (20, -34)]:
        c.line([(cx+238*s, my-196*s), (cx+238*s+dx*s, my-196*s+dy*s)], (110, 74, 44), 8*s)
    # head
    c.blob(cx, hy, 100*s, 96*s, (255, 255, 255), INK, 5, seed=9, sag=5*s)
    c.ell([cx+34*s, hy-70*s, cx+94*s, hy+74*s], (214, 236, 252, 110))
    c.ell([cx-80*s, hy-72*s, cx-28*s, hy-30*s], (255, 255, 255, 230))
    # vendor cap (tilted, sliding)
    cap_cx, cap_cy = cx-14*s, hy-82*s
    c.pieslice([cap_cx-88*s, cap_cy-58*s, cap_cx+88*s, cap_cy+58*s], 180, 360, (255, 255, 255), INK, 5)
    for i in range(-2, 3):
        c.line([(cap_cx+i*34*s, cap_cy-52*s+abs(i)*10*s), (cap_cx+i*40*s, cap_cy-2*s)], accent, 12*s)
    c.rr([cap_cx-96*s, cap_cy-12*s, cap_cx+96*s, cap_cy+14*s], 12*s, accent, INK, 4)
    c.circ(cap_cx, cap_cy-56*s, 12*s, accent, INK, 3.5)
    # sunglasses pushed up on cap brim
    for gx in (cx-52*s, cx+30*s):
        c.rr([gx, hy-118*s, gx+58*s, hy-84*s], 14*s, (40, 48, 70), INK, 4)
        c.line([(gx+10*s, hy-110*s), (gx+30*s, hy-92*s)], (160, 220, 255), 6*s)
    c.line([(cx+6*s, hy-104*s), (cx+30*s, hy-104*s)], INK, 6*s)
    # face: brave grin, raised brows
    c.arc([cx-62*s, hy-52*s, cx-18*s, hy-16*s], 195, 330, INK, 7*s)   # brow L raised
    c.arc([cx+16*s, hy-58*s, cx+60*s, hy-22*s], 210, 345, INK, 7*s)   # brow R
    c.circ(cx-40*s, hy-14*s, 11*s, INK)
    c.circ(cx+38*s, hy-14*s, 11*s, INK)
    c.circ(cx-36*s, hy-18*s, 4*s, (255, 255, 255))
    c.circ(cx+42*s, hy-18*s, 4*s, (255, 255, 255))
    # drooping carrot nose (melting sideways-down)
    c.poly([(cx-4*s, hy+2*s), (cx+96*s, hy+40*s), (cx+2*s, hy+30*s)], (255, 132, 40), INK, 4)
    c.line([(cx+34*s, hy+14*s), (cx+38*s, hy+28*s)], (210, 96, 20), 4*s)
    c.line([(cx+62*s, hy+26*s), (cx+64*s, hy+36*s)], (210, 96, 20), 4*s)
    drip(c, cx+96*s, hy+58*s, 0.8*s, (255, 190, 140))
    # big brave grin with tooth
    c.pieslice([cx-50*s, hy+14*s, cx+38*s, hy+88*s], 5, 175, (140, 44, 54), INK, 5)
    c.pieslice([cx-30*s, hy+44*s, cx+20*s, hy+88*s], 10, 170, (255, 130, 150))
    c.rr([cx-34*s, hy+42*s, cx-6*s, hy+60*s], 4*s, (255, 255, 255), INK, 3)
    # rosy cheeks
    c.ell([cx-92*s, hy+22*s, cx-48*s, hy+52*s], (255, 150, 160, 190))
    c.ell([cx+56*s, hy+44*s, cx+94*s, hy+70*s], (255, 150, 160, 150))
    # sweat drops flying + melt drips
    drip(c, cx-122*s, hy-40*s, 1.0*s)
    drip(c, cx+126*s, hy-66*s, 0.85*s)
    drip(c, cx-104*s, hy+36*s, 0.8*s)
    drip(c, cx+58*s, hy+104*s, 0.9*s)
    drip(c, cx-140*s, my+40*s, 0.9*s)
    drip(c, cx+148*s, by-30*s, 1.0*s)
    # heat waves
    for hx in (cx-150*s, cx+158*s):
        p = [(hx + 12*s*math.sin(t*2.6), hy-30*s - t*90*s) for t in [i/10 for i in range(11)]]
        c.line(p, (255, 150, 80, 200), 6*s)
    return (cx-252*s, my-178*s)  # left hand pos

def crab(c, x, y, s=1.0, coin=True):
    c.shadow([x-58*s, y+26*s, x+58*s, y+52*s], 55)
    for side in (-1, 1):
        for i in range(3):
            c.line([(x+side*38*s, y+16*s), (x+side*(66+i*10)*s, y+(30+i*8)*s)], (232, 92, 70), 8*s)
        # claw
        c.circ(x+side*72*s, y-26*s, 26*s, (255, 116, 84), INK, 4)
        c.poly([(x+side*72*s, y-52*s), (x+side*98*s, y-66*s), (x+side*88*s, y-34*s)],
               (255, 116, 84), INK, 4)
    c.ell([x-52*s, y-34*s, x+52*s, y+36*s], (255, 128, 92), INK, 5)
    c.ell([x-34*s, y+2*s, x+34*s, y+30*s], (255, 190, 150))
    for ex in (-20, 20):
        c.line([(x+ex*s, y-30*s), (x+ex*s, y-56*s)], (232, 92, 70), 7*s)
        c.circ(x+ex*s, y-62*s, 13*s, (255, 255, 255), INK, 4)
        c.circ(x+ex*s-3*s, y-64*s, 6*s, INK)
    c.arc([x-20*s, y-14*s, x+20*s, y+16*s], 10, 170, INK, 5*s)
    c.ell([x-46*s, y-6*s, x-24*s, y+10*s], (255, 160, 140, 200))
    c.ell([x+24*s, y-6*s, x+46*s, y+10*s], (255, 160, 140, 200))
    if coin:
        c.circ(x+96*s, y-84*s, 20*s, (255, 214, 64), (190, 140, 20), 4)
        c.text((x+96*s, y-84*s), "$", 26*s, (150, 100, 10))

def starfish(c, x, y, s=1.0, col=(255, 170, 80)):
    p = []
    for i in range(10):
        a = -math.pi/2 + i*math.pi/5
        r = (46 if i % 2 == 0 else 20) * s
        p.append((x + r*math.cos(a), y + r*math.sin(a)))
    c.poly(p, col, INK, 4)
    for dx, dy in [(0, 0), (-14, -8), (14, -8), (-8, 14), (8, 14)]:
        c.circ(x+dx*s, y+dy*s, 4.5*s, (255, 230, 190))

def beach_bg(c, horizon=472):
    gradient(c, 0, horizon, (94, 196, 244), (196, 240, 255))
    gradient(c, horizon, horizon+190, (36, 178, 196), (110, 224, 222))
    gradient(c, horizon+190, W, (255, 232, 170), (255, 214, 138))
    # sea sparkles + foam waves
    rnd = random.Random(5)
    for i in range(46):
        x, y = rnd.uniform(10, 1010), rnd.uniform(horizon+14, horizon+170)
        ln = rnd.uniform(16, 44)
        c.line([(x, y), (x+ln, y)], (255, 255, 255, 150), 4)
    for wy, amp in [(horizon+178, 10), (horizon+206, 12)]:
        p = [(x, wy + amp*math.sin(x/90)) for x in range(0, 1025, 16)]
        c.line(p, (255, 255, 255, 220), 9)
    # sand speckles
    for i in range(120):
        x, y = rnd.uniform(6, 1018), rnd.uniform(horizon+220, 1016)
        c.circ(x, y, rnd.uniform(2, 4.5), (238, 196, 118, 160))

def sailboat(c, x, y, s=1.0):
    c.poly([(x, y-92*s), (x, y), (x+58*s, y)], (255, 255, 255), INK, 4)
    c.poly([(x-8*s, y-76*s), (x-8*s, y), (x-48*s, y)], (255, 138, 178), INK, 4)
    c.line([(x, y-98*s), (x, y+8*s)], (120, 84, 52), 6*s)
    c.poly([(x-56*s, y+6*s), (x+66*s, y+6*s), (x+44*s, y+34*s), (x-36*s, y+34*s)],
           (255, 99, 99), INK, 4)

def variant1():
    c = C()
    beach_bg(c)
    sun(c, 148, 148, 82)
    cloud(c, 470, 108, 1.0); cloud(c, 820, 84, 0.8); cloud(c, 660, 190, 0.62)
    gull(c, 560, 250, 1.0); gull(c, 640, 300, 0.8); gull(c, 360, 300, 0.7)
    sailboat(c, 880, 512, 0.9)
    umbrella(c, 96, 618, 0.72)
    palm(c, 1002, 740, 0.78, flip=-1)
    # snowman first (cart overlaps his left side), arms+cone on top of cart
    snowman(c, 712, 948, 1.0, arms=False)
    cart(c, 84, 662, 0.98)
    hand = draw_arms(c, 712, 948, 1.0)
    cone_icecream(c, hand[0]-6, hand[1]-118, 1.05)
    crab(c, 902, 928, 0.95)
    starfish(c, 120, 952, 0.9)
    starfish(c, 560, 978, 0.65, (255, 138, 178))
    # bucket + spade
    c.poly([(196, 918), (262, 918), (250, 982), (208, 982)], (255, 99, 99), INK, 4)
    c.arc([196, 884, 262, 940], 180, 360, INK, 5)
    c.line([(272, 980), (304, 940)], (46, 196, 182), 9)
    c.ell([292, 916, 326, 952], (46, 196, 182), INK, 4)
    # beach ball
    c.circ(448, 946, 40, (255, 255, 255), INK, 4)
    c.pieslice([408, 906, 488, 986], 90, 210, (255, 99, 99))
    c.pieslice([408, 906, 488, 986], 210, 330, (255, 214, 64))
    c.pieslice([408, 906, 488, 986], 330, 90, (80, 180, 255))
    c.circ(448, 946, 40, None, INK, 4)
    return c.img

def variant2():
    """Close-up: huge face, cart strip at bottom, cone foreground."""
    c = C()
    beach_bg(c, horizon=420)
    sun(c, 880, 140, 96)
    cloud(c, 220, 100, 0.9); cloud(c, 520, 70, 0.7)
    gull(c, 300, 220, 0.9); gull(c, 660, 260, 0.75)
    palm(c, 60, 640, 0.85, flip=1)
    umbrella(c, 930, 560, 0.8, (46, 196, 182), (255, 248, 235))
    snowman(c, 500, 1006, 1.32, arms=False)
    cart(c, 520, 760, 0.86, accent=(46, 196, 182), accent2=(255, 99, 99))
    hand = draw_arms(c, 500, 1006, 1.32)
    cone_icecream(c, hand[0]-10, hand[1]-150, 1.35)
    crab(c, 150, 930, 1.05)
    starfish(c, 330, 972, 0.8)
    return c.img

def variant3():
    """Wide: snowman+cart left-center, customer queue right."""
    c = C()
    beach_bg(c, horizon=440)
    sun(c, 140, 140, 78)
    cloud(c, 520, 96, 0.95); cloud(c, 860, 120, 0.8)
    gull(c, 420, 240, 0.9); gull(c, 700, 210, 0.7)
    sailboat(c, 770, 486, 0.8)
    palm(c, 975, 690, 0.95, flip=-1)
    umbrella(c, 880, 640, 0.85)
    snowman(c, 430, 940, 0.92, accent=(46, 196, 182), arms=False)
    cart(c, 470, 680, 0.92, accent=(46, 196, 182), accent2=(255, 170, 60))
    hand = draw_arms(c, 430, 940, 0.92)
    cone_icecream(c, hand[0]-4, hand[1]-108, 0.95)
    crab(c, 150, 936, 0.9)
    crab(c, 820, 952, 0.72, coin=False)
    starfish(c, 640, 978, 0.7)
    starfish(c, 300, 986, 0.55, (255, 138, 178))
    return c.img

if __name__ == "__main__":
    import sys, os
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidates")
    os.makedirs(out, exist_ok=True)
    for i, fn in enumerate([variant1, variant2, variant3], 1):
        img = fn().resize((1024, 1024), Image.LANCZOS)
        p = os.path.join(out, f"cand{i}.png")
        img.save(p, optimize=True)
        print(p, os.path.getsize(p))
