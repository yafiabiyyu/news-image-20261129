#!/usr/bin/env python3
"""One-page newspaper front page for Sunday 29 November 2026.

Deterministic: same bytes on every run. Writes entry.png (1024x1024).

Land outlines come from Natural Earth 1:110m land (public domain), projected
equirectangularly at draw time from land_rings.json.
"""
import json
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 24
CREAM = (244, 238, 226)
INK = (22, 18, 14)
RED = (176, 31, 26)
BLUE = (32, 78, 138)
NAVY = (23, 33, 45)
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
    x = (W - total) // 2 if cx is None else cx - total / 2
    for c, w in zip(text, widths):
        d.text((x, y), c, font=f, fill=fill)
        x += w + gap


# ------------------------------------------------------------------ masthead
rule(18, 3)
spaced("THE WORLD IN ONE DAY", 26, font(SANS, 18), RED, gap=6)
date_txt = "Sunday 29 November 2026"
f_date = fit(date_txt, SERIF, 74, W - 2 * M - 4)
center(date_txt, 48, f_date, INK)
rule(114, 2)
rule(119, 5)

# ------------------------------------------------------------------ map band
MY0, MH = 126, 152
MX0, MW = M, 400
d.rectangle([MX0, MY0, MX0 + MW, MY0 + MH], fill=NAVY)
rings = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "land_rings.json")))
LON0, LON1 = -180.0, 180.0
LAT0, LAT1 = 84.0, -58.0


def proj(lon, lat):
    x = MX0 + (lon - LON0) / (LON1 - LON0) * MW
    y = MY0 + (LAT0 - lat) / (LAT0 - LAT1) * MH
    return (x, y)


for ring in rings:
    pts = [proj(lo, la) for lo, la in ring]
    if len(pts) > 2:
        d.polygon(pts, fill=(226, 217, 200))

PINS = [(40.4, -3.7), (46.9, 7.4), (50.4, 30.5), (31.5, 34.45), (26.5, 57.1),
        (12.5, 29.5), (29.9, 69.3), (23.8, 90.4), (-7.4, 109.7), (37.6, 127.0),
        (-4.3, 15.3), (9.1, 7.4), (-37.8, 145.0), (28.5, -80.6), (38.9, -77.0),
        (48.2, 16.4), (24.7, 46.7), (35.2, 24.9), (44.5, 11.3), (51.5, -0.1),
        (25.5, 51.5), (-15.8, -47.9)]
for la, lo in PINS:
    x, y = proj(lo, la)
    d.ellipse([x - 2.6, y - 2.6, x + 2.6, y + 2.6], fill=RED)
    d.ellipse([x - 2.6, y - 2.6, x + 2.6, y + 2.6], outline=CREAM, width=1)
d.text((MX0 + 7, MY0 + 7), "WHERE IT HAPPENED", font=font(SANS, 8.5), fill=(244, 238, 226))
d.text((MX0 + 7, MY0 + MH - 13), "32 stories · 10 regions · 22 cities", font=font(SANS_R, 7), fill=(190, 182, 168))

# timeline, right of the map
TX = 440
d.text((TX, MY0 + 4), "THE DAY IN UTC", font=font(SANS, 10), fill=RED)
TIMELINE = [
    ("00:00", "A US drone hits a fishing boat off Sirik, Iran says"),
    ("08:00", "Spain's polls open; 38.6m voters eligible"),
    ("11:00", "Swiss polling closes on four national votes"),
    ("15:47", "Cygnus NG-25 lifts off for the space station"),
    ("19:00", "Spain's polls close and counting begins"),
    ("21:30", "PP declares victory; Sánchez concedes"),
]
ty = MY0 + 20
for t, txt in TIMELINE:
    d.text((TX, ty), t, font=font(SANS, 9), fill=INK)
    d.text((TX + 40, ty), txt, font=font(SANS_R, 9), fill=BODY)
    d.line([TX + 34, ty + 5, TX + 37, ty + 5], fill=RED, width=2)
    ty += 21
d.line([TX - 10, MY0 + 2, TX - 10, MY0 + MH - 2], fill=HAIR, width=1)

# ------------------------------------------------------------------ stat strip
stats = [
    ("184", "of 350 seats", "Spain's right bloc"),
    ("2", "tankers hit", "mines in Hormuz"),
    ("10", "civilians", "killed in Ukraine"),
    ("5,800", "US flights", "delayed, 639 cut"),
    ("6,025", "Ebola deaths", "in DR Congo"),
]
sy = 290
cell = (W - 2 * M) / len(stats)
for i, (num, l1, l2) in enumerate(stats):
    x0 = M + i * cell
    if i:
        d.line([x0, sy + 2, x0, sy + 44], fill=HAIR, width=1)
    nx = x0 + cell / 2
    f_num = fit(num, SERIF, 30, cell - 16)
    d.text((nx - tw(num, f_num) / 2, sy), num, font=f_num, fill=RED)
    f_l = font(SANS_R, 9.5)
    d.text((nx - tw(l1, f_l) / 2, sy + 34), l1, font=f_l, fill=BODY)
    d.text((nx - tw(l2, f_l) / 2, sy + 45), l2, font=f_l, fill=BODY)

# ------------------------------------------------------------------ lead: Spain
y = 346
spaced("E U R O P E", y, font(SANS, 12), RED, gap=4)
y += 17
f_head = fit("SPAIN TURNS RIGHT", SERIF, 40, W - 2 * M)
d.text((M, y), "SPAIN TURNS RIGHT", font=f_head, fill=INK)
y += th("SPAIN TURNS RIGHT", f_head) + 5
deck = "PP 132 and Vox 52 take 184 of 350 seats; Sánchez concedes after eight years"
f_deck = font(SERIF_R, 17)
d.text((M, y), deck, font=f_deck, fill=INK)
y += 22
by = y + 3
bh = 20
seats = [("PP 132", 132, BLUE), ("PSOE 116", 116, (200, 26, 40)),
         ("VOX 52", 52, (86, 132, 46)), ("OTH 50", 50, (150, 142, 130))]
x = M
for lab, n, col in seats:
    w = round((W - 2 * M) * n / 350)
    d.rectangle([x, by, x + w, by + bh], fill=col)
    d.text((x + (w - tw(lab, font(SANS, 11))) / 2, by + 4), lab, font=font(SANS, 11), fill=CREAM)
    x += w
d.rectangle([M, by, W - M, by + bh], outline=INK, width=2)
lead_end = by + bh

# ------------------------------------------------------------------ panels
rule(lead_end + 10, 2)
PW = (W - 2 * M - 2 * 10) // 3
PH = 186
PY0 = lead_end + 20
GAP = 10


def icon_tanker(dr, x, y, s):
    dr.polygon([(x, y + 0.58 * s), (x + s, y + 0.58 * s), (x + 0.86 * s, y + 0.86 * s),
                (x + 0.14 * s, y + 0.86 * s)], fill=INK)
    dr.rectangle([x + 0.60 * s, y + 0.36 * s, x + 0.76 * s, y + 0.56 * s], fill=INK)
    dr.rectangle([x + 0.18 * s, y + 0.46 * s, x + 0.50 * s, y + 0.56 * s], fill=INK)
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


PANELS = [
    ("MIDDLE EAST", "TANKERS BURN IN HORMUZ",
     "Iran says two tankers struck mines, one a 2m-barrel supertanker; a US drone hit a fishing boat off Sirik.",
     "A fifth of the world's oil crosses the strait: every closure is a price shock.",
     icon_tanker),
    ("UKRAINE", "KYIV OFFERS A FRONT-LINE TRUCE",
     "10 civilians killed as 700+ drones hit one region; Zelensky says he will stop on the current lines.",
     "A truce there would freeze the war where it stands, not settle it.",
     icon_drone),
    ("GAZA", "ISRAEL BACKS A GAZA FORCE",
     "The cabinet approves a pilot deployment of international troops whose only mission is to disarm Hamas.",
     "Disarming Hamas is the condition Israel sets for any reconstruction.",
     icon_helmet),
]

f_icon = 54
for i, (kicker, head, detail, why, ic) in enumerate(PANELS):
    x0 = M + i * (PW + GAP)
    y0 = PY0
    if i:
        d.line([x0 - GAP // 2, y0 + 4, x0 - GAP // 2, y0 + PH - 8], fill=HAIR, width=1)
    ic(d, x0 + 2, y0, f_icon)
    tx = x0 + f_icon + 8
    tw_ = PW - f_icon - 8
    spaced(kicker, y0 + 1, font(SANS, 9), RED, gap=2, cx=tx + tw_ / 2)
    fh = font(SERIF, 18)
    yy = y0 + 13
    for line in wrap(head, fh, tw_):
        d.text((tx, yy), line, font=fh, fill=INK)
        yy += 20
    yy = max(yy, y0 + f_icon + 2)
    fd = font(SANS_R, 11)
    for line in wrap(detail, fd, PW):
        d.text((x0, yy), line, font=fd, fill=BODY)
        yy += 13
    yy += 2
    fw = font(SANS, 9.5)
    d.text((x0, yy), "WHY IT MATTERS", font=fw, fill=RED)
    yy += 11
    for line in wrap(why, font(SANS_R, 10), PW)[:2]:
        d.text((x0, yy), line, font=font(SANS_R, 10), fill=(90, 82, 72))
        yy += 11.5
    assert yy <= y0 + PH + 8, (kicker, yy - y0)

# ------------------------------------------------------------------ digest
BRIEFS = [
    ("SUDAN", "Two drone strikes in West Kordofan kill 14 civilians"),
    ("SWITZERLAND", "Four votes: pension funding rejected 55-45"),
    ("PAKISTAN", "11 coal miners shot dead in Kohlu, Balochistan"),
    ("YEMEN", "Houthis set truce terms: ceasefire and open ports"),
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
    ("SPORT", "NFL: Giants 34-30 Colts; Texans beat Ravens in overtime"),
    ("SPORT", "NFL: Jets 23-12 Dolphins; Jaguars 37-20 Titans"),
    ("SPORT", "NBA: Wembanyama's 40 points sink the Celtics 126-105"),
    ("SPORT", "NBA: Hawks 132-108 Knicks, their sixth straight win"),
    ("SPORT", "Rugby: France beat South Africa 40-34 at Twickenham"),
    ("SPORT", "Tennis: Italy beat Spain to keep the Davis Cup"),
    ("SPORT", "F1: Antonelli wins the Qatar Grand Prix, his 10th"),
    ("SPORT", "Football: Everton hold Liverpool in the Merseyside derby"),
    ("SPORT", "Football: Bournemouth win at Fulham in the late kick-off"),
]

rule(PY0 + PH + 10, 2)
by0 = PY0 + PH + 20
BW = (W - 2 * M - 3 * 7) / 4
BH = (958 - by0) / 7
for i, (region, text) in enumerate(BRIEFS):
    row, col = divmod(i, 4)
    x0 = M + col * (BW + 7)
    y0 = by0 + row * BH
    col_region = BLUE if region == "SPORT" else RED
    d.ellipse([x0, y0 + 3, x0 + 4, y0 + 7], fill=col_region)
    d.text((x0 + 9, y0), region, font=font(SANS, 8.5), fill=col_region)
    fh = font(SANS, 10)
    yy = y0 + 10
    for line in wrap(text, fh, BW - 9)[:2]:
        d.text((x0 + 9, yy), line, font=fh, fill=INK)
        yy += 11.5

# ------------------------------------------------------------------ footer
fy = 972
rule(fy, 2)
d.text((M, fy + 4), "32 stories · 10 regions · every item dated 29 November 2026 · sources: Xinhua, AP, Reuters, AFP, IRIB, Swissinfo, F1, NBA, NFL · map: Natural Earth",
       font=font(SANS_R, 8.5), fill=SOFT)
d.text((M, fy + 15), "Left out as the day before: Taiwan's referendum, the California quake and Albania's protest, all 28 November.",
       font=font(SANS_R, 8.5), fill=SOFT)

img.save("entry.png", optimize=True)
print("saved", img.size)
