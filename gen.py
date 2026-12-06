#!/usr/bin/env python3
"""Render entry.png: one-page illustrated digest of Saturday 5 December 2026.
Family B layout: 30 numbered stories, 13 pictured scenes, 1024x1024.
Geometry unique to b729: dark bottom band (map + ALSO), mustard KPI rail,
heroes in a row, 5x2 scene-card grid, right-weighted masthead date.
Facts are taken unchanged from the verified 5 Dec pool; status labels kept.
"""
import math, os, textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (24, 26, 32); PAPER = (243, 236, 216); CARD = (252, 249, 240)
NAVY = (13, 38, 48); TEAL = (16, 92, 96); RED = (176, 32, 40)
MUST = (232, 176, 52); SAND = (226, 210, 172); GREY = (92, 96, 104)
WHITE = (255, 255, 255); SKY = (168, 205, 224); SEA = (52, 110, 150)

def font(size, serif=False, bold=False):
    names = []
    if serif:
        names = ["DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf",
                 "LiberationSerif-Bold.ttf" if bold else "LiberationSerif-Regular.ttf"]
    else:
        names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
                 "LiberationSans-Bold.ttf" if bold else "LiberationSans-Regular.ttf"]
    for root in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/",
                 "/usr/share/fonts/"):
        for n in names:
            p = root + n
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, f, fill=INK, anchor="la", spacing=2):
    d.multiline_text((x, y), s, font=f, fill=fill, anchor=anchor, spacing=spacing)

def para(x, y, s, f, maxw, fill=INK, lh=None, maxlines=9):
    lh = lh or int(f.size * 1.22)
    for i, ln in enumerate(wrap(s, f, maxw)[:maxlines]):
        d.text((x, y + i * lh), ln, font=f, fill=fill)
    return y + min(len(wrap(s, f, maxw)), maxlines) * lh

def pill(x, y, s, bg, fg=WHITE):
    f = font(10, bold=True)
    w = d.textlength(s, font=f) + 14
    d.rounded_rectangle([x, y, x + w, y + 17], 8, fill=bg)
    d.text((x + 7, y + 3), s, font=f, fill=fg)
    return x + w

def num_badge(x, y, n, bg=RED):
    d.ellipse([x, y, x + 26, y + 26], fill=bg, outline=WHITE, width=2)
    d.text((x + 13, y + 13), str(n), font=font(13, bold=True), fill=WHITE, anchor="mm")

# ---------- scene painter: 13 distinct pictured scenes ----------
def scene(kind, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=SKY)
    cx, cy = x + w // 2, y + h // 2
    if kind == "ballot":  # Gambia: ballot drum + marbles
        d.rectangle([x, y + h - 26, x + w, y + h], fill=(196, 150, 84))
        for i, c in enumerate([(40, 130, 70), (200, 60, 50), (50, 90, 180)]):
            bx = x + 34 + i * (w - 68) // 2
            d.rounded_rectangle([bx - 26, y + h - 78, bx + 26, y + h - 22], 6, fill=c)
            d.rectangle([bx - 16, y + h - 88, bx + 16, y + h - 76], fill=INK)
            d.ellipse([bx - 8, y + 16 + i * 6, bx + 8, y + 32 + i * 6], fill=WHITE, outline=INK)
        d.ellipse([x + w - 52, y + 10, x + w - 16, y + 46], fill=MUST)
    elif kind == "barrage":  # Kyiv: night skyline, drones, missiles
        d.rectangle([x, y, x + w, y + h], fill=(24, 30, 58))
        for i in range(9):
            bx = x + 8 + i * (w - 16) // 9; bh = 34 + (i * 37) % 52
            d.rectangle([bx, y + h - bh, bx + (w // 11), y + h], fill=(10, 12, 24))
            for wy in range(y + h - bh + 8, y + h - 8, 14):
                d.rectangle([bx + 5, wy, bx + 11, wy + 7], fill=MUST)
        for i in range(7):
            px, py = x + 24 + i * (w - 48) // 6, y + 18 + (i * 23) % 34
            d.line([px - 9, py, px + 9, py], fill=WHITE, width=2)
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)
        d.line([x + 20, y + 12, cx, y + h - 44], fill=(255, 170, 60), width=3)
        d.ellipse([cx - 14, y + h - 58, cx + 14, y + h - 30], fill=(255, 140, 40))
    elif kind == "court":  # Fort Hood: columns + flag
        d.rectangle([x, y + h - 24, x + w, y + h], fill=(150, 140, 120))
        d.polygon([(x + 18, y + 34), (cx, y + 10), (x + w - 18, y + 34)], fill=(238, 232, 218))
        for i in range(6):
            bx = x + 30 + i * (w - 60) // 5
            d.rectangle([bx - 7, y + 38, bx + 7, y + h - 26], fill=(238, 232, 218))
        d.line([cx, y + 10, cx, y - 2 + 34], fill=INK, width=3)
        d.rectangle([cx, y + 2, cx + 44, y + 24], fill=RED)
        d.rectangle([cx, y + 2, cx + 18, y + 13], fill=(40, 60, 140))
    elif kind == "jet":
        d.rectangle([x, y + h - 34, x + w, y + h], fill=SEA)
        for i in range(6):
            d.arc([x + 10 + i * w // 6, y + h - 30, x + 44 + i * w // 6, y + h - 12], 180, 360, fill=WHITE, width=2)
        d.polygon([(cx - 52, cy), (cx + 40, cy - 8), (cx + 58, cy), (cx + 6, cy + 6),
                   (cx - 18, cy + 20), (cx - 30, cy + 5)], fill=(90, 100, 112))
        d.polygon([(cx - 6, cy - 5), (cx - 30, cy - 20), (cx - 12, cy - 20), (cx + 12, cy - 6)], fill=(70, 80, 94))
        d.ellipse([cx + 44, cy + 22, cx + 76, cy + 40], fill=(220, 120, 40))  # drone boat
        d.line([cx + 60, cy + 22, cx + 60, cy + 4], fill=INK, width=2)
        d.ellipse([x + 22, y + 14, x + 40, y + 32], fill=WHITE, outline=INK)  # parachute pilot
        d.arc([x + 14, y + 4, x + 48, y + 30], 180, 360, fill=RED, width=4)
    elif kind == "shield":
        d.rectangle([x, y + h - 30, x + w, y + h], fill=(214, 182, 128))
        for i in range(7):
            bx = x + 10 + i * (w - 20) // 7; bh = 14 + (i * 11) % 20
            d.rectangle([bx, y + h - 30 - bh, bx + w // 9, y + h - 30], fill=(232, 220, 196))
        d.arc([x + 18, y + 6, x + w - 18, y + h + 26], 180, 360, fill=TEAL, width=5)
        d.line([x + w - 30, y + 8, cx + 16, cy], fill=RED, width=3)
        d.ellipse([cx + 8, cy - 8, cx + 24, cy + 8], fill=(255, 150, 40))
    elif kind == "tunnel":
        d.rectangle([x, y, x + w, y + h], fill=(70, 74, 82))
        d.pieslice([cx - 58, y + 14, cx + 58, y + h + 66], 180, 360, fill=(18, 18, 22))
        d.rectangle([cx - 58, cy + 8, cx + 58, y + h], fill=(18, 18, 22))
        for i, c in enumerate([(255, 90, 30), (255, 150, 40), (255, 200, 70)]):
            d.polygon([(cx - 30 + i * 24, y + h - 6), (cx - 16 + i * 24, y + 8 + i * 5),
                       (cx - 2 + i * 24, y + h - 6)], fill=c)
        d.rectangle([x + 12, y + h - 30, x + 52, y + h - 12], fill=(200, 60, 50))
    elif kind == "mine":
        d.polygon([(x, y + h), (x + w * 0.34, y + 22), (x + w * 0.58, y + h)], fill=(150, 112, 78))
        d.polygon([(x + w * 0.4, y + h), (x + w * 0.72, y + 12), (x + w, y + h)], fill=(120, 88, 60))
        d.polygon([(x + w * 0.66, y + 26), (x + w * 0.72, y + 12), (x + w * 0.79, y + 27)], fill=WHITE)
        d.rectangle([cx - 24, y + h - 40, cx + 24, y + h - 8], fill=(60, 48, 38))
        d.polygon([(cx - 30, y + h - 40), (cx, y + h - 58), (cx + 30, y + h - 40)], fill=INK)
        d.ellipse([x + w - 44, y + 10, x + w - 18, y + 36], fill=MUST)
    elif kind == "bitcoin":
        d.rectangle([x, y, x + w, y + h], fill=(26, 28, 40))
        pts = [(x + 14 + i * (w - 28) // 6, y + 8 + [4, 12, 8, 20, 26, 32, 36][i] * h // 52)
               for i in range(7)]
        d.line(pts, fill=RED, width=4)
        for p in pts:
            d.ellipse([p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4], fill=WHITE)
        d.ellipse([x + 14, y + h - 46, x + 52, y + h - 8], fill=(247, 147, 26))
        d.text((x + 33, y + h - 27), "B", font=font(24, bold=True), fill=WHITE, anchor="mm")
        d.text((x + w - 12, y + h - 12), "<$50k", font=font(15, bold=True), fill=MUST, anchor="rs")
    elif kind == "power":
        d.rectangle([x, y, x + w, y + h], fill=(30, 34, 48))
        d.line([cx, y + h, cx - 30, y + 22], fill=(160, 166, 178), width=4)
        d.line([cx, y + h, cx + 30, y + 22], fill=(160, 166, 178), width=4)
        d.line([cx - 46, y + 30, cx + 46, y + 30], fill=(160, 166, 178), width=4)
        d.line([x + 6, y + 16, cx - 46, y + 30], fill=(120, 126, 138), width=2)
        d.line([cx + 46, y + 30, x + w - 6, y + 14], fill=(120, 126, 138), width=2)
        d.ellipse([x + w - 46, y + 8, x + w - 20, y + 34], fill=(238, 238, 220))
        for i in range(5):
            d.rectangle([x + 14 + i * (w - 28) // 5, y + h - 22, x + 30 + i * (w - 28) // 5, y + h - 6],
                        fill=(16, 18, 28), outline=(90, 96, 110))
    elif kind == "forum":
        d.rectangle([x, y + h - 22, x + w, y + h], fill=(214, 190, 150))
        d.pieslice([cx - 52, y + 8, cx + 52, y + h + 30], 180, 360, fill=TEAL)
        d.line([cx, y + 8, cx, y - 4], fill=INK, width=3)
        for i in range(5):
            bx = x + 26 + i * (w - 52) // 4
            d.rectangle([bx - 6, y + h - 36, bx + 6, y + h - 22], fill=(240, 234, 220))
        d.rectangle([x + 16, y + h - 42, x + w - 16, y + h - 34], fill=(240, 234, 220))
    elif kind == "tanker":
        d.rectangle([x, y + h - 32, x + w, y + h], fill=SEA)
        d.polygon([(x + 16, y + h - 34), (x + w - 16, y + h - 34), (x + w - 36, y + h - 14),
                   (x + 36, y + h - 14)], fill=(44, 48, 58))
        for i in range(3):
            bx = x + 40 + i * (w - 80) // 2
            d.rounded_rectangle([bx - 24, y + h - 58, bx + 24, y + h - 34], 8, fill=(196, 90, 44))
        d.polygon([(cx - 16, y + h - 56), (cx, y + 10), (cx + 18, y + h - 56)], fill=(255, 120, 36))
        d.polygon([(cx - 7, y + h - 56), (cx + 1, y + 30), (cx + 10, y + h - 56)], fill=(255, 196, 64))
        d.ellipse([cx - 20, y + 2, cx + 24, y + 26], fill=(70, 72, 80))
    elif kind == "lab":
        d.rectangle([x + 26, y + 20, x + w - 26, y + h - 4], fill=(226, 228, 232))
        d.polygon([(x + 18, y + 22), (cx, y + 8), (x + w - 18, y + 22)], fill=(110, 116, 128))
        for i in range(4):
            d.rectangle([x + 40 + i * (w - 80) // 3 - 10, y + h - 20, x + 40 + i * (w - 80) // 3 + 10, y + h - 8],
                        fill=MUST if i % 2 else SKY)
        d.polygon([(cx - 12, y + 20), (cx + 4, y + 2), (cx + 16, y + 18), (cx + 30, y + 6),
                   (cx + 22, y + 24)], fill=(255, 140, 40))
        d.ellipse([x + w - 52, y + h - 44, x + w - 24, y + h - 16], outline=TEAL, width=4)
        d.text((x + w - 38, y + h - 30), "OK", font=font(11, bold=True), fill=TEAL, anchor="mm")
    elif kind == "podium":
        d.rectangle([x, y, x + w, y + h], fill=(44, 58, 96))
        d.rectangle([cx - 34, cy + 2, cx + 34, y + h - 8], fill=(120, 84, 52))
        d.rectangle([cx - 42, cy - 8, cx + 42, cy + 4], fill=(96, 64, 40))
        d.ellipse([cx - 16, y + 12, cx + 16, y + 44], fill=(232, 196, 164))
        d.polygon([(cx - 26, cy - 6), (cx, y + 40), (cx + 26, cy - 6)], fill=(28, 32, 48))
        d.line([cx - 30, cy - 4, cx - 12, y + 34], fill=INK, width=3)
        d.ellipse([cx - 17, y + 28, cx - 7, y + 38], fill=INK)
        d.line([cx + 30, cy - 4, cx + 12, y + 34], fill=INK, width=3)
        d.ellipse([cx + 7, y + 28, cx + 17, y + 38], fill=INK)

# ---------- masthead (dark, date right-weighted) ----------
d.rectangle([0, 0, W, 96], fill=NAVY)
d.rectangle([612, 0, W, 96], fill=MUST)
d.rectangle([0, 96, W, 100], fill=RED)
text(18, 12, "THE DAILY", font(25, serif=True, bold=True), WHITE)
text(18, 42, "LEDGER", font(25, serif=True, bold=True), MUST)
text(18, 74, "30 stories  •  13 pictured  •  one page", font(11, bold=True), (190, 214, 220))
text(W - 18, 10, "Saturday", font(30, serif=True, bold=True), NAVY, anchor="ra")
text(W - 18, 44, "5 December 2026", font(34, serif=True, bold=True), NAVY, anchor="ra")
text(W - 18, 80, "morning edition", font(11, bold=True), RED, anchor="ra")

# ---------- red ticker ----------
d.rectangle([0, 100, W, 126], fill=RED)
text(14, 105, "LIVE WIRE  ▸  Gambia votes  •  Kyiv barrage: 123 drones, 25 cruise missiles  •  "
              "Hormuz F-16 down, cause disputed  •  Bitcoin below $50k",
     font(13.5 if False else 13, bold=True), WHITE)

# ---------- KPI rail (mustard, 7 exact figures) ----------
kpis = [("1.15M", "Gambia voters"), ("4", "killed Kyiv/Kaniv"), ("123", "drones overnight"),
        ("26", "dead Fujian fire"), ("5 + ~30", "Reko Diq dead/hostages"),
        ("1961", "last US execution"), ("3rd", "night over Riyadh")]
d.rectangle([0, 126, W, 182], fill=TEAL)
kx = 10
widths = [116, 140, 140, 134, 184, 142, 148]
for (num, lab), kw in zip(kpis, widths):
    d.rounded_rectangle([kx, 132, kx + kw - 8, 176], 7, fill=(250, 240, 208))
    text(kx + 9, 136, num, font(21, bold=True), RED if num in ("4", "26") else NAVY)
    para(kx + 9, 158, lab.replace("\n", " "), font(10.5 if False else 10, bold=True), kw - 24, INK, lh=11, maxlines=2)
    kx += kw

# ---------- 3 heroes (left→right: Fort Hood 3, Gambia 1, Kyiv 2) ----------
heroes = [
    (3, "AMERICAS · JUSTICE", "court", "Fort Hood: Hasan firing squad set for 1pm CST",
     "Scheduled: first US military execution since 1961; killed 13 in 2009.",
     "WHY: a 65-year pause may end today.", "CONFIRMED", NAVY),
    (1, "AFRICA · POLITICS", "ballot", "Gambia votes as Barrow seeks a third term",
     "1.15M voters cast marbles for 7 candidates.",
     "WHY: a third-term test for a young democracy.", "CONFIRMED", TEAL),
    (2, "EUROPE · WAR", "barrage", "Russian barrage hits Kyiv and Kaniv overnight",
     "123 drones, 25 cruise missiles; 4 killed. Kaniv dam: CLAIM, traffic closed.",
     "WHY: air defence and the grid face a winter test.", "CONFIRMED", RED),
]
hx = 12
for n, kick, kind, head, body, why, status, accent in heroes:
    hw = 328
    d.rounded_rectangle([hx, 190, hx + hw, 452], 10, fill=CARD, outline=SAND, width=2)
    scene(kind, hx + 8, 198, hw - 16, 118)
    num_badge(hx + 14, 204, n)
    text(hx + 10, 322, kick, font(11, bold=True), accent)
    y = para(hx + 10, 338, head, font(20, serif=True, bold=True), hw - 20, INK, lh=23, maxlines=2)
    y = para(hx + 10, y + 3, body, font(13), hw - 20, (52, 54, 62), lh=16, maxlines=2)
    para(hx + 10, 424, why, font(11, bold=True), hw - 20, NAVY, lh=13, maxlines=2)
    pill(hx + hw - 112, 206, status, accent)
    hx += hw + 8

# ---------- 10 pictured scene cards (5 x 2) ----------
cards = [
    (4, "MIDDLE EAST · DEFENCE", "jet", "US F-16 down near Hormuz off Oman",
     "Pilot ejected, rescued by drone boat. Cause disputed.", "CLAIM", RED),
    (5, "MIDDLE EAST · SECURITY", "shield", "Houthi missile downed over Riyadh, 3rd night",
     "Farasan pier hit, limited damage reported.", "REPORTED", TEAL),
    (6, "ASIA · DISASTER", "tunnel", "Fujian tunnel truck fire kills 26",
     "Fire inside the tunnel left 26 dead.", "CONFIRMED", RED),
    (7, "ASIA · SECURITY", "mine", "Reko Diq mine attack: 5 killed",
     "~24–30 hostages incl. foreigners; 950+ secured.", "REPORTED", TEAL),
    (8, "MARKETS · CRYPTO", "bitcoin", "Bitcoin slides below $50k",
     "~$41–45k intraday range; quantum/AI fears cited.", "REPORTED", (150, 90, 10)),
    (9, "EUROPE · ENERGY", "power", "Ukraine: all-day power cuts",
     "Cuts follow strikes on the grid.", "CONFIRMED", NAVY),
    (10, "MIDDLE EAST · DIPLOMACY", "forum", "Doha Forum opens amid stalemate",
     "Iran/US deadlock; Araghchi in focus.", "REPORTED", TEAL),
    (11, "MIDDLE EAST · SHIPPING", "tanker", "Tankers hit, on fire off Fujairah",
     "Incidents near Hormuz, off the UAE coast.", "REPORTED", RED),
    (12, "EUROPE · INCIDENT", "lab", "Sarov explosion: 5 dead",
     "Radiation reported normal. Dated 4–5 Dec.", "REPORTED", NAVY),
    (13, "AMERICAS · POLITICS", "podium", "Waltz named White House press secretary",
     "New face for the briefing room.", "REPORTED", TEAL),
]
for i, (n, kick, kind, head, body, status, accent) in enumerate(cards):
    col, row = i % 5, i // 5
    x, y, cw, ch = 12 + col * 202, 460 + row * 146, 194, 140
    tint = CARD if (col + row) % 2 == 0 else (238, 230, 208)
    d.rounded_rectangle([x, y, x + cw, y + ch], 9, fill=tint, outline=SAND, width=2)
    scene(kind, x + 6, y + 6, cw - 12, 46)
    num_badge(x + 10, y + 9, n, accent)
    pill(x + cw - 84, y + 10, status, accent)
    text(x + 8, y + 56, kick, font(9, bold=True), accent)
    yy = para(x + 8, y + 68, head, font(13, serif=True, bold=True), cw - 16, INK, lh=15, maxlines=2)
    para(x + 8, yy + 2, body, font(11), cw - 16, (58, 60, 68), lh=13, maxlines=2)

# ---------- dark bottom band: map (left) + ALSO (right) ----------
d.rectangle([0, 752, W, 972], fill=NAVY)
d.rectangle([516, 752, W, 972], fill=(250, 240, 208))
text(16, 760, "WHERE IT HAPPENED — pin numbers match story numbers", font(12, bold=True), MUST)
mx, my, mw, mh = 16, 784, 492, 172
d.rounded_rectangle([mx, my, mx + mw, my + mh], 10, fill=(196, 222, 232))
# simplified continents (whole world, schematic)
land = (120, 164, 110)
continents = [
    [(30, 38), (96, 24), (140, 44), (126, 78), (96, 88), (74, 116), (58, 92), (34, 74)],          # N America
    [(88, 104), (116, 104), (128, 132), (104, 164), (92, 140)],                                    # S America
    [(226, 34), (262, 26), (282, 48), (258, 62), (232, 56)],                                       # Europe
    [(232, 66), (282, 62), (300, 96), (278, 140), (252, 150), (236, 104)],                         # Africa
    [(284, 30), (392, 20), (448, 44), (430, 84), (376, 96), (330, 78), (300, 58)],                 # Asia
    [(330, 84), (356, 84), (350, 116), (336, 104)],                                                 # S Asia
    [(404, 118), (452, 112), (462, 142), (420, 152)],                                               # Oceania
]
for poly in continents:
    d.polygon([(mx + px, my + py) for px, py in poly], fill=land, outline=(84, 120, 82))
pins = [(1, 236, 92), (2, 274, 42), (3, 86, 64), (4, 330, 60), (5, 292, 88),
        (6, 416, 74), (7, 358, 86), (10, 314, 100), (11, 338, 94), (12, 338, 36)]
for n, px, py in pins:
    d.ellipse([mx + px - 10, my + py - 10, mx + px + 10, my + py + 10], fill=RED, outline=WHITE, width=2)
    d.text((mx + px, my + py), str(n), font=font(10, bold=True), fill=WHITE, anchor="mm")
text(mx + 8, my + mh - 18, "Schematic world map — pins approximate", font(9, bold=True), (52, 84, 96))

text(528, 760, "ALSO TODAY", font(15, serif=True, bold=True), NAVY)
text(660, 762, "CONF=confirmed · REP=reported · CLM=claim", font(10, bold=True), (110, 90, 60))
also = [
    (14, "Hezbollah: Qassem protest campaign", "REP"),
    (15, "China-linked hackers: Artex claim; China denies", "CLM"),
    (16, "Gambia marbles: 7 candidates", "CONF"),
    (17, "Farasan pier hit, limited damage", "REP"),
    (18, "Kaniv dam hit claim; traffic closed", "CLM"),
    (19, "Reko Diq: 950+ people secured", "REP"),
    (20, "Quantum/AI fears weigh on Bitcoin", "REP"),
    (21, "Hormuz pilot rescued by drone boat", "REP"),
    (22, "Cause: Iran friendly-fire vs US SAM", "CLM"),
    (23, "25 cruise missiles overnight", "CONF"),
    (24, "1.15M voters registered, Gambia", "CONF"),
    (25, "Hasan killed 13 at Fort Hood, 2009", "CONF"),
    (26, "Araghchi at Doha; talks stall", "REP"),
    (27, "Sarov radiation reported normal", "REP"),
]
for i, (n, s, st) in enumerate(also):
    col, row = divmod(i, 7)
    ax, ay = 528 + col * 248, 784 + row * 26
    d.ellipse([ax, ay, ax + 20, ay + 20], fill=MUST)
    d.text((ax + 10, ay + 10), str(n), font=font(10, bold=True), fill=NAVY, anchor="mm")
    para(ax + 26, ay - 1, s, font(11), 168, INK, lh=12, maxlines=2)
    pill(ax + 198, ay + 1, st, TEAL if st == "REP" else (RED if st == "CLM" else (70, 110, 160)))

# ---------- DATE CHECK + footer ----------
d.rectangle([0, 972, W, 1000], fill=(250, 240, 208))
text(14, 978, "DATE CHECK 28–30 (4 Dec finals, kept out of the leads):  "
              "28 Bolton 6 months prison  •  29 US jobs −6,000 in Nov  •  30 Tunisia migrants 23 dead",
     font(12, bold=True), (120, 60, 20))
d.rectangle([0, 1000, W, H], fill=INK)
text(14, 1005, "Sources: wire/aggregator reports cross-checked against the day's consensus pool. "
               "CONFIRMED = verified · REPORTED = single-source reports · CLAIM = disputed/unverified.",
     font(10), (216, 220, 226))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out)
print("wrote", out, img.size)
