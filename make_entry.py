#!/usr/bin/env python3
"""Draw one newspaper front page summing up 29 November 2026's world news.

Deterministic: same bytes every run. Output: entry.png (1024x1024).
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 26
CREAM = (243, 237, 225)
INK = (23, 19, 15)
RED = (176, 31, 26)
SOFT = (122, 114, 103)
BODY = (62, 56, 48)
HAIR = (198, 188, 172)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)


def font(path, size):
    return ImageFont.truetype(path, size)


def tw(text, f):
    return d.textbbox((0, 0), text, font=f)[2]


def th(text, f):
    b = d.textbbox((0, 0), text, font=f)
    return b[3]


def fit(text, path, max_size, width, min_size=10):
    size = max_size
    while size > min_size and tw(text, font(path, size)) > width:
        size -= 1
    return font(path, size)


def center(text, y, f, fill=INK):
    d.text(((W - tw(text, f)) // 2, y), text, font=f, fill=fill)


def wrap(text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, f) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def rule(y, thick=2, x0=M, x1=W - M, color=INK):
    d.rectangle([x0, y, x1, y + thick - 1], fill=color)


def spaced(text, y, f, fill=INK, gap=6, cx=None):
    widths = [tw(c, f) for c in text]
    total = sum(widths) + gap * (len(text) - 1)
    x = (W - total) // 2 if cx is None else cx - total // 2
    for c, w in zip(text, widths):
        d.text((x, y), c, font=f, fill=fill)
        x += w + gap


# ---------------------------------------------------------------- masthead
rule(28, 3)
spaced("THE WORLD IN ONE DAY", 41, font(SANS, 25), RED, gap=7)
center("S U N D A Y", 76, font(SANS, 22), SOFT)
date_txt = "29 NOVEMBER 2026"
f_date = fit(date_txt, SERIF, 92, W - 2 * M - 8)
center(date_txt, 100, f_date, INK)
rule(202, 2)
rule(208, 6)

# ---------------------------------------------------------------- lead: Spain
y = 214
spaced("E U R O P E", y, font(SANS, 20), RED, gap=5)
y += 24
f_head = fit("SPAIN TURNS RIGHT", SERIF, 88, W - 2 * M)
d.text((M, y), "SPAIN TURNS RIGHT", font=f_head, fill=INK)
y += th("SPAIN TURNS RIGHT", f_head) + 8

deck = "PP 134 seats, Vox 52: a 186-seat right majority. Sánchez concedes."
f_deck = font(SERIF_R, 22)
d.text((M, y), deck, font=f_deck, fill=INK)
y += 26

# 350-seat bar: PP, PSOE, Vox, others
bar_x0, bar_x1 = M, W - M
by = y + 6
bh = 30
seats = [("PP", 134, (32, 78, 138), "PP 134"), ("PSOE", 115, (200, 26, 40), "PSOE 115"),
         ("Vox", 52, (86, 132, 46), "VOX 52"), ("Others", 49, (150, 142, 130), "OTH 49")]
x = bar_x0
f_num = font(SANS, 18)
for name, n, col, lab in seats:
    w = round((bar_x1 - bar_x0) * n / 350)
    d.rectangle([x, by, x + w, by + bh], fill=col)
    d.text((x + (w - tw(lab, f_num)) // 2, by + 6), lab, font=f_num, fill=CREAM)
    x += w
d.rectangle([bar_x0, by, bar_x1, by + bh], outline=INK, width=2)
lead_end = by + bh + 8
assert lead_end < 406, lead_end

# ---------------------------------------------------------------- panels
rule(406, 2)
PW = (W - 2 * M - 2 * 14) // 3
PH = 252
PY0 = 420
GAP = 12


def icon_tanker(dr, x, y, s):
    dr.polygon([(x, y + 0.60 * s), (x + s, y + 0.60 * s), (x + 0.87 * s, y + 0.84 * s),
                (x + 0.13 * s, y + 0.84 * s)], fill=INK)
    dr.rectangle([x + 0.60 * s, y + 0.38 * s, x + 0.76 * s, y + 0.58 * s], fill=INK)
    dr.rectangle([x + 0.18 * s, y + 0.48 * s, x + 0.50 * s, y + 0.58 * s], fill=INK)
    dr.line([x + 0.28 * s, y + 0.48 * s, x + 0.28 * s, y + 0.38 * s], fill=INK, width=3)
    dr.line([x + 0.28 * s, y + 0.38 * s, x + 0.42 * s, y + 0.38 * s], fill=INK, width=3)
    # drone above
    dr.polygon([(x + 0.10 * s, y + 0.06 * s), (x + 0.38 * s, y + 0.06 * s),
                (x + 0.24 * s, y + 0.20 * s)], fill=RED)
    dr.line([x + 0.08 * s, y + 0.04 * s, x + 0.14 * s, y + 0.08 * s], fill=RED, width=3)
    dr.line([x + 0.40 * s, y + 0.04 * s, x + 0.34 * s, y + 0.08 * s], fill=RED, width=3)
    dr.line([x + 0.24 * s, y + 0.20 * s, x + 0.24 * s, y + 0.26 * s], fill=RED, width=3)
    dr.ellipse([x + 0.42 * s, y + 0.26 * s, x + 0.54 * s, y + 0.38 * s], fill=RED)
    for ang in ((0.38, 0.18), (0.58, 0.30), (0.48, 0.14)):
        dr.ellipse([x + (ang[0] - 0.02) * s, y + (ang[1] - 0.02) * s,
                    x + (ang[0] + 0.02) * s, y + (ang[1] + 0.02) * s], fill=RED)


def icon_drone(dr, x, y, s):
    dr.rectangle([x + 0.36 * s, y + 0.40 * s, x + 0.64 * s, y + 0.60 * s], fill=INK)
    for (bx, by_, ex, ey) in ((0.36, 0.40, 0.10, 0.16), (0.64, 0.40, 0.90, 0.16),
                              (0.36, 0.60, 0.10, 0.84), (0.64, 0.60, 0.90, 0.84)):
        dr.line([x + bx * s, y + by_ * s, x + ex * s, y + ey * s], fill=INK, width=6)
        dr.ellipse([x + (ex - 0.11) * s, y + (ey - 0.035) * s,
                    x + (ex + 0.11) * s, y + (ey + 0.035) * s], outline=RED, width=4)
    dr.ellipse([x + 0.47 * s, y + 0.71 * s, x + 0.53 * s, y + 0.77 * s], fill=RED)


def icon_helmet(dr, x, y, s):
    blue = (38, 84, 150)
    dr.arc([x + 0.18 * s, y + 0.18 * s, x + 0.82 * s, y + 0.70 * s], 180, 360, fill=blue, width=10)
    dr.rectangle([x + 0.15 * s, y + 0.43 * s, x + 0.85 * s, y + 0.49 * s], fill=blue)
    dr.rectangle([x + 0.44 * s, y + 0.12 * s, x + 0.56 * s, y + 0.43 * s], fill=blue)
    dr.rectangle([x + 0.05 * s, y + 0.62 * s, x + 0.95 * s, y + 0.68 * s], fill=INK)
    dr.polygon([(x + 0.14 * s, y + 0.62 * s), (x + 0.27 * s, y + 0.44 * s),
                (x + 0.36 * s, y + 0.62 * s)], fill=INK)
    dr.polygon([(x + 0.60 * s, y + 0.62 * s), (x + 0.73 * s, y + 0.40 * s),
                (x + 0.86 * s, y + 0.62 * s)], fill=INK)


def icon_pump(dr, x, y, s):
    dr.rectangle([x + 0.42 * s, y + 0.54 * s, x + 0.52 * s, y + 0.86 * s], fill=INK)
    dr.polygon([(x + 0.28 * s, y + 0.86 * s), (x + 0.66 * s, y + 0.86 * s),
                (x + 0.58 * s, y + 0.76 * s), (x + 0.36 * s, y + 0.76 * s)], fill=INK)
    dr.line([x + 0.47 * s, y + 0.54 * s, x + 0.22 * s, y + 0.24 * s], fill=INK, width=8)
    dr.line([x + 0.22 * s, y + 0.24 * s, x + 0.70 * s, y + 0.30 * s], fill=INK, width=8)
    dr.line([x + 0.70 * s, y + 0.30 * s, x + 0.80 * s, y + 0.46 * s], fill=INK, width=8)
    dr.ellipse([x + 0.04 * s, y + 0.08 * s, x + 0.34 * s, y + 0.38 * s], outline=RED, width=5)
    dr.line([x + 0.11 * s, y + 0.22 * s, x + 0.27 * s, y + 0.22 * s], fill=RED, width=4)


def icon_ballot(dr, x, y, s):
    dr.rectangle([x + 0.10 * s, y + 0.44 * s, x + 0.90 * s, y + 0.88 * s], fill=INK)
    dr.rectangle([x + 0.30 * s, y + 0.42 * s, x + 0.70 * s, y + 0.47 * s], fill=CREAM)
    dr.rectangle([x + 0.40 * s, y + 0.16 * s, x + 0.60 * s, y + 0.50 * s], fill=CREAM, outline=INK, width=3)
    dr.rectangle([x + 0.46 * s, y + 0.30 * s, x + 0.54 * s, y + 0.46 * s], fill=RED)
    dr.rectangle([x + 0.47 * s, y + 0.22 * s, x + 0.53 * s, y + 0.36 * s], fill=RED)
    # swiss cross badge
    dr.rectangle([x + 0.06 * s, y + 0.04 * s, x + 0.22 * s, y + 0.20 * s], fill=RED)
    dr.rectangle([x + 0.126 * s, y + 0.07 * s, x + 0.154 * s, y + 0.17 * s], fill=CREAM)
    dr.rectangle([x + 0.085 * s, y + 0.105 * s, x + 0.195 * s, y + 0.133 * s], fill=CREAM)


def icon_flame(dr, x, y, s):
    dr.polygon([(x + 0.50 * s, y + 0.06 * s), (x + 0.70 * s, y + 0.44 * s),
                (x + 0.60 * s, y + 0.56 * s), (x + 0.84 * s, y + 0.50 * s),
                (x + 0.74 * s, y + 0.88 * s), (x + 0.26 * s, y + 0.88 * s),
                (x + 0.16 * s, y + 0.52 * s), (x + 0.40 * s, y + 0.56 * s),
                (x + 0.30 * s, y + 0.38 * s)], fill=RED)
    dr.ellipse([x + 0.40 * s, y + 0.62 * s, x + 0.60 * s, y + 0.84 * s], fill=(250, 200, 60))


PANELS = [
    ("MIDDLE EAST", "TANKERS BURN IN HORMUZ",
     "Iran: US drone hits fishing boat; a supertanker strikes a mine", icon_tanker),
    ("UKRAINE", "10 CIVILIANS KILLED IN UKRAINE",
     "Kyiv hits elite Rubicon drone unit; Zelensky open to truce", icon_drone),
    ("GAZA", "ISRAEL BACKS GAZA FORCE",
     "Pilot deployment of international troops to disarm Hamas", icon_helmet),
    ("ENERGY", "OPEC+ PUTS OFF 2027 QUOTAS",
     "Capacity review by March; new output levels due by June", icon_pump),
    ("SWITZERLAND", "SWISS REJECT PENSION TAX RISE",
     "Four national votes; 13th-pension funding loses 55-45", icon_ballot),
    ("SUDAN", "14 DIE IN SUDAN DRONE STRIKES",
     "Attacks hit a civilian car and a market in West Kordofan", icon_flame),
]

f_icon_h = 84
for i, (kicker, head, detail, ic) in enumerate(PANELS):
    row, col = divmod(i, 3)
    x0 = M + col * (PW + GAP)
    y0 = PY0 + row * (PH + GAP)
    if col > 0:
        d.line([x0 - GAP // 2, y0 + 6, x0 - GAP // 2, y0 + PH - 6], fill=HAIR, width=1)
    ic(d, x0 + PW // 2 - f_icon_h // 2, y0, f_icon_h)
    spaced(kicker, y0 + f_icon_h + 6, font(SANS, 15), RED, gap=3, cx=x0 + PW // 2)
    fh = font(SERIF, 27)
    yy = y0 + f_icon_h + 28
    for line in wrap(head, fh, PW):
        d.text((x0, yy), line, font=fh, fill=INK)
        yy += 30
    fd = font(SANS_R, 16)
    yy += 2
    for line in wrap(detail, fd, PW):
        d.text((x0, yy), line, font=fd, fill=BODY)
        yy += 19
    assert yy <= y0 + PH, (kicker, yy - y0)

# ---------------------------------------------------------------- footer
fy = 946
rule(fy, 2)
spaced("ALSO TODAY", fy + 12, font(SANS, 15), RED, gap=3, cx=M + 50)
f_item = font(SANS_R, 15)
items = [
    "Pakistan: 11 coal miners shot dead in Balochistan",
    "Greece: 190 rescued off Crete in a single day",
    "US: 5,800 flights delayed, 639 cancelled",
    "F1: Antonelli wins the Qatar Grand Prix",
]
col_w = (W - 2 * M - 132 - 6) // 2
for i, it in enumerate(items):
    cx = M + 132 + (i % 2) * (col_w + 6)
    cy = fy + 9 + (i // 2) * 22
    d.ellipse([cx, cy + 5, cx + 5, cy + 10], fill=INK)
    d.text((cx + 11, cy), it, font=f_item, fill=BODY)

img.save("entry.png", optimize=True)
print("saved", img.size)
