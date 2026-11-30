#!/usr/bin/env python3
"""One-page newspaper front page for Sunday 29 November 2026.

Deterministic: same bytes on every run. Writes entry.png (1024x1024).
Every item is dated 29 November 2026; the date-check line at the foot names
the stories deliberately left out because they belong to the day before.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 24
CREAM = (244, 238, 226)
INK = (22, 18, 14)
RED = (176, 31, 26)
BLUE = (32, 78, 138)
SOFT = (120, 112, 101)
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
    return d.textbbox((0, 0), text, font=f)[3]


def fit(text, path, max_size, width, min_size=6):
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
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def rule(y, thick=2, x0=M, x1=W - M, color=INK):
    d.rectangle([x0, y, x1, y + thick - 1], fill=color)


def spaced(text, y, f, fill=INK, gap=5, cx=None):
    widths = [tw(c, f) for c in text]
    total = sum(widths) + gap * (len(text) - 1)
    x = (W - total) // 2 if cx is None else cx - total // 2
    for c, w in zip(text, widths):
        d.text((x, y), c, font=f, fill=fill)
        x += w + gap


# ------------------------------------------------------------------ masthead
rule(20, 3)
spaced("THE WORLD IN ONE DAY", 30, font(SANS, 20), RED, gap=6)
date_txt = "Sunday 29 November 2026"
f_date = fit(date_txt, SERIF, 80, W - 2 * M - 4)
center(date_txt, 52, f_date, INK)
rule(140, 2)
rule(145, 5)

# ------------------------------------------------------------------ stat strip
stats = [
    ("184", "of 350 seats", "Spain's right bloc"),
    ("2", "tankers hit", "mines in Hormuz"),
    ("10", "civilians", "killed in Ukraine"),
    ("5,800", "US flights", "delayed, 639 cut"),
    ("6,025", "Ebola deaths", "in DR Congo"),
]
sy = 156
cell = (W - 2 * M) / len(stats)
for i, (num, l1, l2) in enumerate(stats):
    x0 = M + i * cell
    if i:
        d.line([x0, sy + 4, x0, sy + 50], fill=HAIR, width=1)
    nx = x0 + cell / 2
    f_num = fit(num, SERIF, 36, cell - 16)
    d.text((nx - tw(num, f_num) / 2, sy), num, font=f_num, fill=RED)
    f_l = font(SANS_R, 10)
    d.text((nx - tw(l1, f_l) / 2, sy + 40), l1, font=f_l, fill=BODY)
    d.text((nx - tw(l2, f_l) / 2, sy + 52), l2, font=f_l, fill=BODY)

# ------------------------------------------------------------------ lead: Spain
y = 228
spaced("E U R O P E", y, font(SANS, 14), RED, gap=4)
y += 20
f_head = fit("SPAIN TURNS RIGHT", SERIF, 46, W - 2 * M)
d.text((M, y), "SPAIN TURNS RIGHT", font=f_head, fill=INK)
y += th("SPAIN TURNS RIGHT", f_head) + 6
deck = "PP 132 seats and Vox 52 take 184 of 350; Sánchez concedes after eight years"
f_deck = font(SERIF_R, 19)
for line in wrap(deck, f_deck, W - 2 * M):
    d.text((M, y), line, font=f_deck, fill=INK)
    y += 23

by = y + 6
bh = 24
seats = [("PP 132", 132, BLUE), ("PSOE 116", 116, (200, 26, 40)),
         ("VOX 52", 52, (86, 132, 46)), ("OTH 50", 50, (150, 142, 130))]
x = M
for lab, n, col in seats:
    w = round((W - 2 * M) * n / 350)
    d.rectangle([x, by, x + w, by + bh], fill=col)
    f_lab = font(SANS, 13)
    d.text((x + (w - tw(lab, f_lab)) / 2, by + 5), lab, font=f_lab, fill=CREAM)
    x += w
d.rectangle([M, by, W - M, by + bh], outline=INK, width=2)
lead_end = by + bh

# ------------------------------------------------------------------ panels
rule(lead_end + 12, 2)
PW = (W - 2 * M - 2 * 10) // 3
PH = 150
PY0 = lead_end + 22
GAP = 10


def icon_tanker(dr, x, y, s):
    dr.polygon([(x, y + 0.58 * s), (x + s, y + 0.58 * s), (x + 0.86 * s, y + 0.86 * s),
                (x + 0.14 * s, y + 0.86 * s)], fill=INK)
    dr.rectangle([x + 0.60 * s, y + 0.36 * s, x + 0.76 * s, y + 0.56 * s], fill=INK)
    dr.rectangle([x + 0.18 * s, y + 0.46 * s, x + 0.50 * s, y + 0.56 * s], fill=INK)
    dr.line([x + 0.28 * s, y + 0.46 * s, x + 0.28 * s, y + 0.36 * s], fill=INK, width=3)
    dr.line([x + 0.28 * s, y + 0.36 * s, x + 0.44 * s, y + 0.36 * s], fill=INK, width=3)
    dr.polygon([(x + 0.08 * s, y + 0.06 * s), (x + 0.36 * s, y + 0.06 * s),
                (x + 0.22 * s, y + 0.20 * s)], fill=RED)
    dr.line([x + 0.22 * s, y + 0.20 * s, x + 0.22 * s, y + 0.26 * s], fill=RED, width=3)
    dr.ellipse([x + 0.40 * s, y + 0.26 * s, x + 0.52 * s, y + 0.38 * s], fill=RED)


def icon_drone(dr, x, y, s):
    dr.rectangle([x + 0.36 * s, y + 0.40 * s, x + 0.64 * s, y + 0.60 * s], fill=INK)
    for (bx, by_, ex, ey) in ((0.36, 0.40, 0.10, 0.16), (0.64, 0.40, 0.90, 0.16),
                              (0.36, 0.60, 0.10, 0.84), (0.64, 0.60, 0.90, 0.84)):
        dr.line([x + bx * s, y + by_ * s, x + ex * s, y + ey * s], fill=INK, width=5)
        dr.ellipse([x + (ex - 0.11) * s, y + (ey - 0.035) * s,
                    x + (ex + 0.11) * s, y + (ey + 0.035) * s], outline=RED, width=3)


def icon_helmet(dr, x, y, s):
    blue = (38, 84, 150)
    dr.arc([x + 0.18 * s, y + 0.18 * s, x + 0.82 * s, y + 0.70 * s], 180, 360, fill=blue, width=7)
    dr.rectangle([x + 0.15 * s, y + 0.43 * s, x + 0.85 * s, y + 0.49 * s], fill=blue)
    dr.rectangle([x + 0.44 * s, y + 0.12 * s, x + 0.56 * s, y + 0.43 * s], fill=blue)
    dr.rectangle([x + 0.05 * s, y + 0.62 * s, x + 0.95 * s, y + 0.68 * s], fill=INK)
    dr.polygon([(x + 0.14 * s, y + 0.62 * s), (x + 0.27 * s, y + 0.44 * s),
                (x + 0.36 * s, y + 0.62 * s)], fill=INK)


def icon_flame(dr, x, y, s):
    dr.polygon([(x + 0.50 * s, y + 0.06 * s), (x + 0.70 * s, y + 0.44 * s),
                (x + 0.60 * s, y + 0.56 * s), (x + 0.84 * s, y + 0.50 * s),
                (x + 0.74 * s, y + 0.88 * s), (x + 0.26 * s, y + 0.88 * s),
                (x + 0.16 * s, y + 0.52 * s), (x + 0.40 * s, y + 0.56 * s),
                (x + 0.30 * s, y + 0.38 * s)], fill=RED)
    dr.ellipse([x + 0.40 * s, y + 0.62 * s, x + 0.60 * s, y + 0.84 * s], fill=(250, 200, 60))


def icon_ballot(dr, x, y, s):
    dr.rectangle([x + 0.10 * s, y + 0.44 * s, x + 0.90 * s, y + 0.88 * s], fill=INK)
    dr.rectangle([x + 0.30 * s, y + 0.42 * s, x + 0.70 * s, y + 0.47 * s], fill=CREAM)
    dr.rectangle([x + 0.40 * s, y + 0.16 * s, x + 0.60 * s, y + 0.50 * s], fill=CREAM, outline=INK, width=2)
    dr.rectangle([x + 0.46 * s, y + 0.30 * s, x + 0.54 * s, y + 0.46 * s], fill=RED)


def icon_pick(dr, x, y, s):
    dr.line([x + 0.30 * s, y + 0.86 * s, x + 0.62 * s, y + 0.30 * s], fill=INK, width=9)
    dr.arc([x + 0.30 * s, y + 0.02 * s, x + 0.92 * s, y + 0.44 * s], 200, 340, fill=INK, width=9)
    dr.rectangle([x + 0.20 * s, y + 0.78 * s, x + 0.34 * s, y + 0.90 * s], fill=RED)


PANELS = [
    ("MIDDLE EAST", "TANKERS BURN IN HORMUZ",
     "Iran: two tankers hit mines, one a 2m-barrel supertanker; a US drone hit a fishing boat off Sirik",
     icon_tanker),
    ("UKRAINE", "KYIV OFFERS A FRONT-LINE TRUCE",
     "10 civilians killed as 700+ drones hit one region; Zelensky ready to stop on current lines",
     icon_drone),
    ("GAZA", "ISRAEL BACKS A GAZA FORCE",
     "Cabinet approves a pilot deployment of international troops to disarm Hamas",
     icon_helmet),
    ("SUDAN", "14 DIE IN DRONE STRIKES",
     "Two attacks hit a civilian car and a market in West Kordofan",
     icon_flame),
    ("SWITZERLAND", "SWISS REJECT PENSION TAX RISE",
     "Four national votes: 13th-pension funding loses 55-45; fireworks ban passes",
     icon_ballot),
    ("PAKISTAN", "11 COAL MINERS SHOT DEAD",
     "Gunmen ambushed two vehicles in Kohlu, Balochistan; police hunt the attackers",
     icon_pick),
]

f_icon = 44
for i, (kicker, head, detail, ic) in enumerate(PANELS):
    row, col = divmod(i, 3)
    x0 = M + col * (PW + GAP)
    y0 = PY0 + row * (PH + GAP)
    if col:
        d.line([x0 - GAP // 2, y0 + 4, x0 - GAP // 2, y0 + PH - 4], fill=HAIR, width=1)
    ic(d, x0, y0, f_icon)
    tx = x0 + f_icon + 10
    tw_ = PW - f_icon - 10
    spaced(kicker, y0, font(SANS, 10), RED, gap=2, cx=x0 + (PW + f_icon + 10) / 2)
    fh = font(SERIF, 19)
    yy = y0 + 15
    lines = wrap(head, fh, tw_)
    if len(lines) > 2:
        fh = font(SERIF, 17)
        lines = wrap(head, fh, tw_)
    for line in lines[:3]:
        d.text((tx, yy), line, font=fh, fill=INK)
        yy += fh.size + 2
    fd = font(SANS_R, 12)
    yy += 1
    for line in wrap(detail, fd, tw_)[:4]:
        d.text((tx, yy), line, font=fd, fill=BODY)
        yy += 14

# ------------------------------------------------------------------ briefs
BRIEFS = [
    ("YEMEN", "Houthis set truce terms: a full ceasefire and open ports"),
    ("SAUDI ARABIA", "Air defences stop three missiles aimed at Riyadh"),
    ("ISRAEL", "Netanyahu and Eisenkot meet over a unity government"),
    ("GREECE", "190 rescued off Crete in a day; 1,000 over the weekend"),
    ("NIGERIA", "Bandits kill 14 and burn 50 homes in Niger State"),
    ("INDIA", "13 killed as an SUV hits a truck in Jharkhand"),
    ("BANGLADESH", "Two killed in Shariatpur as Hasina backers clash"),
    ("INDONESIA", "Landslide in Banjarnegara kills four; two missing"),
    ("SOUTH KOREA", "Brokers agree a 10.76tn-won fund to steady the KOSPI"),
    ("DR CONGO", "Ebola deaths pass 6,000; 12,254 confirmed cases"),
    ("USA", "Cygnus NG-25 lifts off toward the space station"),
    ("USA", "Trump: Nvidia's next chip will far outrun Blackwell"),
    ("AUSTRIA", "OPEC+ holds Q1 quotas and puts 2027 off to June"),
    ("AUSTRALIA", "Victoria's results declared: Jess Wilson to be premier"),
    ("PAKISTAN", "Pakistan sends troops to Saudi Arabia under a defence pact"),
    ("SPORT", "Hull win 3-2 at Crystal Palace; Newcastle 1-0 at Brighton"),
    ("SPORT", "Everton hold Liverpool in the Merseyside derby"),
    ("SPORT", "NFL: Giants 34-30 Colts; Texans beat Ravens in overtime"),
    ("SPORT", "NFL: Jets 23-12 Dolphins; Jaguars 37-20 Titans"),
    ("SPORT", "NBA: Wembanyama's 40 points sink the Celtics, 126-105"),
    ("SPORT", "NBA: Hawks 132-108 Knicks, their sixth win in a row"),
    ("SPORT", "Rugby: France beat South Africa 40-34 at Twickenham"),
    ("SPORT", "Tennis: Italy beat Spain to keep the Davis Cup"),
    ("SPORT", "F1: Antonelli wins the Qatar Grand Prix, his 10th"),
]

rule(PY0 + 2 * PH + GAP + 10, 2)
by0 = PY0 + 2 * PH + GAP + 20
BW = (W - 2 * M - 3 * 7) / 4
BH = (974 - by0) / 6
for i, (region, text) in enumerate(BRIEFS):
    row, col = divmod(i, 4)
    x0 = M + col * (BW + 7)
    y0 = by0 + row * BH
    col_region = (32, 78, 138) if region == "SPORT" else RED
    d.ellipse([x0, y0 + 3, x0 + 4, y0 + 7], fill=col_region)
    d.text((x0 + 9, y0), region, font=font(SANS, 9), fill=col_region)
    fh = font(SANS, 10.5)
    yy = y0 + 11
    for line in wrap(text, fh, BW - 9)[:2]:
        d.text((x0 + 9, yy), line, font=fh, fill=INK)
        yy += 12

# ------------------------------------------------------------------ footer
fy = 978
rule(fy, 2)
d.text((M, fy + 4), "31 stories · 10 regions · every item dated 29 November 2026 · sources: Xinhua, AP, Reuters, AFP, IRIB, Swissinfo, F1, NBA, NFL",
       font=font(SANS_R, 9), fill=SOFT)
d.text((M, fy + 16), "Left out as the day before: Taiwan's referendum, the California quake and Albania's protest, all 28 November.",
       font=font(SANS_R, 9), fill=SOFT)

img.save("entry.png", optimize=True)
print("saved", img.size)
