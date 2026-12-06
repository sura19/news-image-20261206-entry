#!/usr/bin/env python3
"""Draw entry.png for news-image-20261206: Sunday 6 December 2026 in one image.

Runs ONLY at build time (Pillow). The submitted program (main.ts) never runs
this file; it only copies the finished entry.png. All stories and dates were
verified by the main agent to their original sources. Scheduled events are
labelled TODAY; no outcome is invented.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

# ---------- palette ----------
PAPER   = (251, 247, 239)   # warm off-white
NAVY    = (18, 40, 75)
NAVY_D  = (10, 26, 52)
GOLD    = (212, 175, 55)
INK     = (24, 24, 28)
MUTED   = (90, 90, 96)
CARD    = (255, 255, 255)
LINE    = (205, 198, 186)
STRIPBG = (31, 36, 48)      # dark slate for the DATE CHECK strip
STRIP_TX= (235, 232, 222)
AMBER   = (255, 196, 66)

# ---------- fonts ----------
def F(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)

F_TITLE  = F("DejaVuSans-Bold.ttf", 46)
F_SUB    = F("DejaVuSans-Bold.ttf", 24)
F_HONEST = F("DejaVuSans.ttf", 12)
F_SCENE  = F("DejaVuSans-Bold.ttf", 19)
F_CAP    = F("DejaVuSans.ttf", 13)
F_TAG    = F("DejaVuSans-Bold.ttf", 10)
F_BHEAD  = F("DejaVuSans-Bold.ttf", 16)
F_BRIEF  = F("DejaVuSans.ttf", 13)
F_BRIEFB = F("DejaVuSans-Bold.ttf", 13)
F_STRIP_T= F("DejaVuSans-Bold.ttf", 13)
F_STRIP  = F("DejaVuSans.ttf", 11)
F_FOOT   = F("DejaVuSans.ttf", 11)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
OVERFLOWS = []

def text_w(s, font):
    return font.getbbox(s)[2]

def fit_check(s, font, max_w, where):
    """Record (and shrink-report) any string wider than its box."""
    if text_w(s, font) > max_w:
        OVERFLOWS.append(f"{where}: '{s[:40]}...' {text_w(s, font)}px > {max_w}px")

def wrap_rich(segments, max_w):
    """Wrap [(text, font), ...] into lines of (text, font) word runs.
    Returns list of lines; each line is a list of (word, font)."""
    words = []
    for text, font in segments:
        for w in text.split(" "):
            words.append((w, font))
    lines, cur, cur_w = [], [], 0
    for w, font in words:
        ww = text_w(w + " ", font)
        if cur and cur_w + ww > max_w:
            lines.append(cur)
            cur, cur_w = [], 0
        cur.append((w, font))
        cur_w += ww
    if cur:
        lines.append(cur)
    return lines

def draw_rich_line(line, x, y):
    cx = x
    for w, font in line:
        d.text((cx, y), w, font=font, fill=INK)
        cx += text_w(w + " ", font)
    return cx

# ---------- header ----------
d.rectangle([0, 0, W, 116], fill=NAVY)
d.rectangle([0, 116, W, 120], fill=GOLD)
title = "SUNDAY 6 DECEMBER 2026"
fit_check(title, F_TITLE, 1004, "header title")
d.text((10, 8), title, font=F_TITLE, fill=(255, 255, 255))
d.text((10, 60), "THE WORLD IN ONE DAY", font=F_SUB, fill=GOLD)
honest = ("Every story happened, or was first reported, on Sunday 6 December 2026.  "
          "TODAY events were scheduled for today \u2014 results not yet known at draw time.")
fit_check(honest, F_HONEST, 1004, "header honesty line")
d.text((10, 94), honest, font=F_HONEST, fill=(200, 210, 225))

# ---------- scene art helpers ----------
def sky_box(x, y, w, h, top, bottom):
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=c)

def sun(x, y, r, col=(255, 214, 90)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)

def crowd(x, y, w, n, cols):
    import random
    rnd = random.Random(42)
    for i in range(n):
        cx = x + rnd.randint(4, w - 4)
        cy = y + rnd.randint(0, 8)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=cols[i % len(cols)])
        d.rectangle([cx - 4, cy + 3, cx + 4, cy + 10], fill=cols[(i + 1) % len(cols)])

# ---------- scene pictures (each draws inside px,py,pw,ph) ----------
def art_f1(px, py, pw, ph):
    sky_box(px, py, pw, ph, (58, 28, 96), (214, 92, 44))
    sun(px + pw - 52, py + 26, 15)
    d.rectangle([px, py + ph - 34, px + pw, py + ph], fill=(38, 38, 44))  # track
    d.line([(px, py + ph - 34), (px + pw, py + ph - 34)], fill=(255, 255, 255), width=2)
    # two cars: body + cockpit + wheels (wheels straddle the track edge so they read)
    for cx, col in ((px + 52, (214, 48, 49)), (px + 168, (30, 120, 210))):
        d.rounded_rectangle([cx, py + ph - 34, cx + 108, py + ph - 20], radius=6, fill=col)
        d.rounded_rectangle([cx + 38, py + ph - 42, cx + 66, py + ph - 32], radius=4, fill=(20, 20, 24))
        d.ellipse([cx + 46, py + ph - 40, cx + 58, py + ph - 30], fill=(255, 220, 90))  # helmet
        for wx in (cx + 10, cx + 82):
            d.ellipse([wx, py + ph - 20, wx + 20, py + ph - 4], fill=(12, 12, 12))
            d.ellipse([wx + 6, py + ph - 14, wx + 14, py + ph - 8], fill=(120, 120, 120))
    # checkered flag
    fx, fy = px + pw - 34, py + 8
    for r in range(3):
        for c in range(4):
            d.rectangle([fx + c * 7, fy + r * 7, fx + c * 7 + 7, fy + r * 7 + 7],
                        fill=(20, 20, 20) if (r + c) % 2 == 0 else (255, 255, 255))
    d.line([(fx, fy), (fx, fy + 30)], fill=(20, 20, 20), width=2)

def art_chess(px, py, pw, ph):
    d.rectangle([px, py, px + pw, py + ph], fill=(46, 52, 66))
    bs, ox, oy = 24, px + 12, py + 6
    for r in range(4):
        for c in range(4):
            col = (240, 217, 181) if (r + c) % 2 == 0 else (148, 106, 68)
            d.rectangle([ox + c * bs, oy + r * bs, ox + (c + 1) * bs, oy + (r + 1) * bs], fill=col)
    # white king on a light square, black king on a dark square
    def king(cx, cy, body, cross):
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=body, outline=(0, 0, 0), width=1)
        d.line([(cx - 4, cy - 2), (cx + 4, cy - 2)], fill=cross, width=2)
        d.line([(cx, cy - 6), (cx, cy + 2)], fill=cross, width=2)
    king(ox + 1 * bs + 12, oy + 1 * bs + 12, (255, 255, 255), (0, 0, 0))
    king(ox + 2 * bs + 12, oy + 2 * bs + 12, (25, 25, 25), (255, 255, 255))
    d.text((px + 118, py + 12), "GUKESH", font=F_BRIEFB, fill=(255, 255, 255))
    d.text((px + 118, py + 34), "v", font=F_BRIEF, fill=(200, 200, 200))
    d.text((px + 118, py + 52), "SINDAROV", font=F_BRIEFB, fill=(255, 255, 255))
    d.text((px + 118, py + 76), "GAME 10", font=F_TAG, fill=GOLD)

def art_ashes(px, py, pw, ph):
    sky_box(px, py, pw, ph, (126, 180, 220), (220, 232, 240))
    d.rectangle([px, py + 58, px + pw, py + ph], fill=(74, 140, 74))   # outfield
    d.rectangle([px + 96, py + 58, px + 234, py + ph], fill=(214, 196, 150))  # pitch
    # stumps
    for sx in (px + 110, px + 116, px + 122):
        d.line([(sx, py + 66), (sx, py + 84)], fill=(245, 220, 90), width=3)
    for sx in (px + 208, px + 214, px + 220):
        d.line([(sx, py + 66), (sx, py + 84)], fill=(245, 220, 90), width=3)
    # bat + ball (bat angled, blade low)
    d.polygon([(px + 148, py + 70), (px + 158, py + 66), (px + 170, py + 94), (px + 160, py + 98)],
              fill=(190, 140, 70))
    d.ellipse([px + 176, py + 90, px + 186, py + 100], fill=(178, 34, 34))
    d.text((px + 12, py + 10), "ENG 134-6", font=F_BRIEFB, fill=(18, 40, 75))
    d.text((px + 12, py + 30), "trail by 43", font=F_BRIEF, fill=(40, 40, 40))

def art_gambia(px, py, pw, ph):
    sky_box(px, py, pw, ph, (250, 226, 170), (240, 190, 110))
    sun(px + 46, py + 24, 13)
    # three drums: green, red, blue
    for i, col in enumerate(((34, 139, 80), (196, 48, 48), (38, 84, 180))):
        dx = px + 30 + i * 100
        d.rectangle([dx, py + 44, dx + 62, py + 92], fill=col)
        d.ellipse([dx, py + 36, dx + 62, py + 52], fill=tuple(min(255, c + 40) for c in col))
        d.ellipse([dx, py + 86, dx + 62, py + 96], fill=tuple(max(0, c - 30) for c in col))
    # falling marbles
    for mx, my in ((px + 60, py + 22), (px + 165, py + 16), (px + 262, py + 26),
                   (px + 90, py + 30), (px + 235, py + 20)):
        d.ellipse([mx - 4, my - 4, mx + 4, my + 4], fill=(255, 255, 255), outline=(60, 60, 60))
    d.text((px + 12, py + 8), "1.15m VOTERS", font=F_TAG, fill=(90, 60, 10))

def art_ittf(px, py, pw, ph):
    d.rectangle([px, py, px + pw, py + ph], fill=(24, 68, 120))
    # table (trapezoid)
    d.polygon([(px + 30, py + 78), (px + pw - 30, py + 78),
               (px + pw - 8, py + ph - 6), (px + 8, py + ph - 6)], fill=(28, 110, 180))
    d.line([(px + 30, py + 78), (px + pw - 30, py + 78)], fill=(255, 255, 255), width=2)
    # net
    d.line([(px + pw // 2 - 4, py + 52), (px + pw // 2 + 4, py + 52)], fill=(255, 255, 255), width=2)
    d.line([(px + pw // 2, py + 52), (px + pw // 2, py + 78)], fill=(220, 220, 220), width=2)
    # ball + paddle
    d.ellipse([px + 216, py + 26, px + 230, py + 40], fill=(255, 255, 255), outline=(200, 200, 200))
    d.ellipse([px + 84, py + 30, px + 116, py + 62], fill=(200, 40, 40))
    d.rectangle([px + 96, py + 58, px + 104, py + 74], fill=(150, 100, 50))
    d.text((px + 12, py + 8), "CHINA", font=F_BRIEFB, fill=(255, 255, 255))
    d.text((px + 12, py + 28), "v JAPAN", font=F_BRIEFB, fill=(255, 220, 90))

def art_derby(px, py, pw, ph):
    d.rectangle([px, py, px + pw, py + ph], fill=(56, 128, 62))
    d.ellipse([px + 40, py + 14, px + pw - 40, py + ph - 6], outline=(255, 255, 255), width=2)
    d.line([(px + pw // 2, py + 6), (px + pw // 2, py + ph - 6)], fill=(255, 255, 255), width=2)
    # two shirts: red (Arsenal) vs white (Spurs)
    for sx, shirt, shorts in ((px + 66, (200, 30, 30), (255, 255, 255)),
                              (px + 208, (245, 245, 245), (20, 30, 90))):
        d.rounded_rectangle([sx, py + 30, sx + 56, py + 66], radius=8, fill=shirt,
                            outline=(0, 0, 0), width=1)
        d.rectangle([sx + 8, py + 66, sx + 48, py + 80], fill=shorts)
        d.ellipse([sx + 18, py + 12, sx + 38, py + 32], fill=(210, 170, 130))
    d.ellipse([px + pw // 2 - 9, py + ph - 26, px + pw // 2 + 9, py + ph - 8],
              fill=(255, 255, 255), outline=(0, 0, 0))

def art_smat(px, py, pw, ph):
    sky_box(px, py, pw, ph, (16, 44, 80), (52, 90, 140))
    # floodlight beams
    d.polygon([(px + 20, py + 6), (px + 44, py + 6), (px + 90, py + ph), (px + 40, py + ph)],
              fill=(255, 240, 170))
    d.polygon([(px + pw - 44, py + 6), (px + pw - 20, py + 6), (px + pw - 40, py + ph),
               (px + pw - 90, py + ph)], fill=(255, 240, 170))
    # trophy: gold cup
    tx, ty = px + pw // 2, py + 26
    d.polygon([(tx - 26, ty), (tx + 26, ty), (tx + 16, ty + 30), (tx - 16, ty + 30)], fill=(232, 190, 60))
    d.arc([tx - 34, ty + 2, tx - 14, ty + 22], 90, 270, fill=(232, 190, 60), width=4)
    d.arc([tx + 14, ty + 2, tx + 34, ty + 22], -90, 90, fill=(232, 190, 60), width=4)
    d.rectangle([tx - 4, ty + 30, tx + 4, ty + 44], fill=(232, 190, 60))
    d.rectangle([tx - 16, ty + 44, tx + 16, ty + 50], fill=(200, 160, 40))
    d.rectangle([px + 8, py + 74, px + 158, py + 98], fill=(16, 44, 80))
    d.text((px + 12, py + 78), "BARODA v ANDHRA", font=F_BRIEFB, fill=(255, 255, 255))

def art_modi(px, py, pw, ph):
    sky_box(px, py, pw, ph, (255, 190, 90), (250, 140, 60))
    sun(px + pw - 56, py + 26, 14, (255, 240, 180))
    # gopuram: stepped temple tower
    bx = px + pw // 2
    for i, wdt in enumerate((96, 80, 64, 48, 32)):
        y0 = py + ph - 14 - i * 14
        d.rectangle([bx - wdt // 2, y0 - 12, bx + wdt // 2, y0], fill=(176, 92, 28))
        d.rectangle([bx - wdt // 2 - 3, y0 - 2, bx + wdt // 2 + 3, y0], fill=(120, 58, 16))
    d.polygon([(bx - 10, py + ph - 84), (bx + 10, py + ph - 84), (bx, py + ph - 98)], fill=(232, 190, 60))
    d.text((px + 12, py + 8), "TIRUPATI", font=F_BRIEFB, fill=(90, 40, 0))
    d.text((px + 12, py + 28), "& MADURAI", font=F_BRIEFB, fill=(90, 40, 0))

def art_lyon(px, py, pw, ph):
    d.rectangle([px, py, px + pw, py + ph], fill=(14, 20, 48))
    for sx, sy in ((px + 30, py + 14), (px + 90, py + 26), (px + 200, py + 10),
                   (px + 260, py + 30), (px + 150, py + 20)):
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 200))
    # buildings with glowing windows
    for i, (bx, bw, bh) in enumerate(((px + 8, 66, 52), (px + 86, 84, 70), (px + 182, 70, 58),
                                      (px + 262, 58, 46))):
        d.rectangle([bx, py + ph - bh, bx + bw, py + ph], fill=(30, 34, 64))
        for wy in range(py + ph - bh + 8, py + ph - 6, 12):
            for wx in range(bx + 8, bx + bw - 8, 14):
                d.rectangle([wx, wy, wx + 6, wy + 7], fill=(255, 210, 90))
    # light beams
    d.polygon([(px + 120, py + ph - 70), (px + 132, py + ph - 70), (px + 190, py + 4),
               (px + 160, py + 4)], fill=(120, 200, 255))
    d.polygon([(px + 210, py + ph - 58), (px + 220, py + ph - 58), (px + 260, py + 4),
               (px + 240, py + 4)], fill=(255, 150, 220))

# ---------- scenes ----------
SCENES = [
    ("F1: ABU DHABI FINALE", art_f1,
     ["Hadjar on maiden pole; race TODAY 17:00.",
      "58 laps; Red Bull v McLaren level on 456 pts."]),
    ("CHESS: GAME 10, GENEVA", art_chess,
     ["Gukesh (White) v Sindarov, TODAY 15:00 CET.",
      "Sindarov leads 5\u00bd\u20133\u00bd after Game 9 was drawn."]),
    ("ASHES: DAY 4, BRISBANE", art_ashes,
     ["England resume 134-6, trail by 43.",
      "Stokes 4* & Jacks 4*; Root 138, Starc 6-75."]),
    ("GAMBIA COUNTS THE VOTE", art_gambia,
     ["Marbles into drums; results due TONIGHT.",
      "Barrow seeks a 3rd term; 1.15m voters."]),
    ("ITTF FINAL: CHINA v JAPAN", art_ittf,
     ["China v Japan, TODAY 20:00 in Chengdu.",
      "Bronze: Germany v South Korea, 13:30."]),
    ("NORTH LONDON DERBY", art_derby,
     ["Tottenham v Arsenal, TODAY 16:30.",
      "Newcastle\u2013Sunderland & Everton\u2013Fulham 14:00."]),
    ("SMAT FINAL IN NAGPUR", art_smat,
     ["Baroda v Andhra, TODAY 16:30 IST, Nagpur.",
      "Baroda chase a 3rd title; Andhra's first final."]),
    ("MODI: TIRUPATI & MADURAI", art_modi,
     ["DGP conference day 2 in Tirupati;",
      "temple visit in Madurai ~16:45."]),
    ("LYON: FESTIVAL OF LIGHTS", art_lyon,
     ["Light installations glow over the city,",
      "day 2 of the festival (5\u20138 Dec)."]),
]

CELL_W, CELL_H, GAP, ROW_GAP = 330, 178, 7, 6
X0, Y0 = 10, 122
for i, (title, art, caps) in enumerate(SCENES):
    r, c = divmod(i, 3)
    x = X0 + c * (CELL_W + GAP)
    y = Y0 + r * (CELL_H + ROW_GAP)
    d.rounded_rectangle([x, y, x + CELL_W, y + CELL_H], radius=6, fill=CARD, outline=LINE, width=1)
    art(x + 2, y + 2, CELL_W - 4, 104)
    fit_check(title, F_SCENE, CELL_W - 12, f"scene {i+1} title")
    d.text((x + 6, y + 110), title, font=F_SCENE, fill=NAVY)
    for j, cap in enumerate(caps):
        fit_check(cap, F_CAP, CELL_W - 12, f"scene {i+1} cap{j+1}")
        d.text((x + 6, y + 133 + j * 15), cap, font=F_CAP, fill=INK)
    d.text((x + 6, y + 164), "TODAY \u00b7 SUN 6 DEC", font=F_TAG, fill=(176, 92, 28))

grid_end = Y0 + 3 * CELL_H + 2 * ROW_GAP   # 668

# ---------- briefs ----------
BRIEFS = [
    ("LA LIGA TODAY: ", "Osasuna\u2013Elche 13:00, Athletic\u2013Real Madrid 15:15, Getafe\u2013Valencia 17:30, Atl\u00e9tico\u2013Real Betis 20:00 CET."),
    ("SERIE A TODAY: ", "Genoa\u2013Torino 11:30, Lazio\u2013Atalanta 14:00, Juventus\u2013Udinese 17:00, Milan\u2013Parma 19:45 CET."),
    ("BUNDESLIGA TODAY: ", "Revierderby Schalke\u2013Dortmund 14:30; Elversberg\u2013Stuttgart 16:30."),
    ("LIGUE 1 TODAY: ", "Troyes\u2013Lyon 15:00; Marseille\u2013Nice 19:45."),
    ("NFL WEEK 14 TODAY: ", "12 games \u2014 Bills (10-1) at Patriots 16:25 ET; 49ers (10-1) at Giants; Texans at Steelers (SNF 20:20 ET)."),
    ("NBA TODAY: ", "7 games \u2014 Lakers at Thunder headline; Suns @ Rockets, Bucks @ Jazz, Magic @ Cavaliers, Wizards @ Knicks."),
    ("CAPE TOWN SVNS: ", "rugby sevens, day 2 today (5\u20136 Dec)."),
    ("MONT-TREMBLANT: ", "FIS Ski World Cup, day 2 today (5\u20136 Dec)."),
    ("SINGAPORE MARATHON: ", "final day today (4\u20136 Dec)."),
    ("ART BASEL MIAMI: ", "final day today (4\u20136 Dec)."),
    ("ASIA ARTIST AWARDS: ", "day 2 today in Kaohsiung (5\u20136 Dec)."),
    ("DOHA FORUM: ", "closes today (5\u20136 Dec) \u2014 \u201cRedefining Global Trust\u201d; Vance-led talks watched for a pause in the US\u2013Iran war."),
    ("MARKETS: ", "Bitcoin ~$43k Sunday morning (Binance, 00:10 UTC) after losing $50k Fri and $45k Sat \u2014 worst week since 2020, about \u221225%."),
]

bhead = "MORE FROM SUNDAY \u2014 ALL 6 DECEMBER"
d.text((10, grid_end + 6), bhead, font=F_BHEAD, fill=NAVY)
d.line([(10, grid_end + 28), (W - 10, grid_end + 28)], fill=GOLD, width=2)

COL_W = 495
COL_X = [10, 519]
col_y = [grid_end + 34, grid_end + 34]
for i, (lead, rest) in enumerate(BRIEFS):
    col = i % 2
    lines = wrap_rich([(lead, F_BRIEFB), (rest, F_BRIEF)], COL_W)
    if len(lines) > 3:
        OVERFLOWS.append(f"brief {i+1} ({lead.strip()}): {len(lines)} lines, trimming")
        lines = lines[:3]
    y = col_y[col]
    for line in lines:
        draw_rich_line(line, COL_X[col], y)
        y += 15
    col_y[col] = y + 3

brief_end = max(col_y)  # bottom of the taller column

# ---------- DATE CHECK strip ----------
STRIP_ITEMS = [
    "Fort Hood execution (5 Dec)", "Fujian tunnel fire, 26 dead (4 Dec)",
    "Reko Diq hostage deaths (reported 5 Dec)", "F-16 down near Hormuz (4 Dec)",
    "MI6 chief's 600k claim (5 Dec)", "UN Hormuz comment (5 Dec)",
    "Saudi\u2013Houthi response (5 Dec)", "China satellite test (reported 4 Dec)",
    "TSMC Arizona fab (4 Dec)", "Waltz press secretary (4 Dec)",
    "Ebola 12,550 cases (WHO bulletin 4 Dec)", "Kyiv strike, 2 dead (night of 4\u20135 Dec)",
    "S. China Sea water cannon (5 Dec)", "Greece tax portal offline (5 Dec)",
    "Gaza storm wave 3 (5 Dec)", "Araghchi at Doha (5 Dec)",
    "Chelsea 3\u20130 Liverpool (5 Dec)", "Spain PP+Vox 184 seats (30 Nov)",
    "Ecuador floods, 34 dead (30 Nov)", "Kim\u2013Xi talks (1\u20132 Dec)",
]
strip_y = brief_end + 6
d.rectangle([0, strip_y, W, strip_y + 96], fill=STRIPBG)
strip_title = "DATE CHECK \u2014 stories that look like 6 Dec but are NOT (checked to source):"
d.text((10, strip_y + 6), strip_title, font=F_STRIP_T, fill=AMBER)
strip_body = "  \u00b7  ".join(STRIP_ITEMS) + "."
strip_lines = textwrap.wrap(strip_body, width=165)
sy = strip_y + 24
for ln in strip_lines:
    fit_check(ln, F_STRIP, 1004, "strip line")
    d.text((10, sy), ln, font=F_STRIP, fill=STRIP_TX)
    sy += 13
strip_end = sy

# ---------- footer ----------
foot1 = ("Sources: Reuters, AP, BBC, Chess.com, Formula1.com, Cricbuzz, WHO, ABC, PMO India, "
         "ITTF, Premier League, Binance. Drawn by hand in code \u2014 no photos.")
foot2 = "9 scenes \u00b7 13 briefs \u00b7 20 stories checked and excluded above."
fit_check(foot1, F_FOOT, 1004, "footer line 1")
d.text((10, 996), foot1, font=F_FOOT, fill=MUTED)
d.text((10, 1010), foot2, font=F_FOOT, fill=MUTED)

img.save(OUT, optimize=True)
print(f"saved {OUT}  strip_y={strip_y} strip_end={strip_end} brief_end={brief_end}")
print("OVERFLOWS:", OVERFLOWS if OVERFLOWS else "none")
import os
print("bytes:", os.path.getsize(OUT))
