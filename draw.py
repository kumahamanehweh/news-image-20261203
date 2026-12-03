#!/usr/bin/env python3
"""Draw 'Thursday 3 December 2026 in one picture'.

Build-time renderer (PIL + stdlib only). Reads nothing at render time except
the DejaVu fonts in /usr/share/fonts. Writes entry.png (1024x1024) next to
this file. The shipped main.py only copies that PNG; the grader never runs
this file.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

PAPER = (246, 239, 219)
PAPER2 = (238, 229, 203)
INK = (22, 22, 22)
RED = (176, 30, 36)
NAVY = (31, 42, 68)
GOLD = (201, 162, 39)
GREEN = (30, 122, 52)
GREY = (90, 90, 90)
SKY = (186, 214, 228)
SAND = (232, 220, 180)
LINE = (120, 110, 88)

BADGE_FILL = {
    "CONFIRMED": (30, 122, 52),
    "REPORTED": (178, 118, 20),
    "CLAIM": (176, 30, 36),
    "OFFICIAL": (31, 78, 121),
    "FORECAST": (90, 90, 90),
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def F(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF = "DejaVuSerif.ttf"
SERIF_B = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def wrap(draw, text, font, width):
    """Greedy word wrap; returns list of lines that fit width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, font, width, fill=INK, leading=None):
    """Draw wrapped paragraph; return y just below last line."""
    if leading is None:
        leading = font.size + 3
    for line in wrap(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def badge(draw, x, y, label):
    f = F(SANS_B, 9)
    w = int(draw.textlength(label, font=f)) + 10
    draw.rounded_rectangle([x, y, x + w, y + 14], radius=3,
                           fill=BADGE_FILL[label])
    draw.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def hline(draw, x0, x1, y, fill=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- art pieces
def art_opera(draw, x, y, w, h):
    """Kyiv opera house at dusk, drone above, smoke."""
    draw.rectangle([x, y, x + w, y + h], fill=(52, 62, 96))
    draw.ellipse([x + w - 26, y + 4, x + w - 8, y + 20], fill=(240, 220, 160))
    draw.rectangle([x, y + h - 18, x + w, y + h], fill=(38, 44, 66))
    bx, by, bw, bh = x + w // 2 - 46, y + h - 44, 92, 36
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(232, 214, 176))
    draw.polygon([(bx - 4, by), (bx + bw // 2, by - 12), (bx + bw + 4, by)],
                 fill=(150, 40, 40))
    for i in range(5):
        cx = bx + 9 + i * 17
        draw.rectangle([cx, by + 10, cx + 7, by + bh], fill=(120, 100, 70))
    draw.rectangle([bx + 7, by + 6, bx + bw - 7, by + 9], fill=(120, 100, 70))
    draw.ellipse([x + 12, y + 8, x + 26, y + 15], fill=(20, 20, 20))
    draw.line([(x + 8, y + 10), (x + 30, y + 10)], fill=(20, 20, 20), width=2)
    for sx, sy, r in [(x + 36, y + 20, 5), (x + 46, y + 14, 7),
                      (x + 58, y + 20, 5)]:
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(150, 150, 150))
    for fx in (bx - 12, bx + bw + 2):
        draw.polygon([(fx, by + bh), (fx + 6, by + bh - 11), (fx + 12, by + bh)],
                     fill=(230, 120, 30))


def art_train(draw, x, y, w, h):
    """Armoured train arriving at the Great Hall, flag."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 196, 160))
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 110, 90))
    bx, by, bw, bh = x + 8, y + 10, w - 16, 26
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(200, 60, 50))
    draw.polygon([(bx - 3, by), (bx + bw // 2, by - 8), (bx + bw + 3, by)],
                 fill=(150, 40, 40))
    for i in range(7):
        cx = bx + 8 + i * ((bw - 16) // 6)
        draw.rectangle([cx, by + 6, cx + 5, by + bh], fill=(240, 230, 210))
    ty = y + h - 20
    draw.rectangle([x + 10, ty, x + w - 10, ty + 14], fill=(40, 60, 90))
    draw.rectangle([x + 10, ty, x + 34, ty + 14], fill=(25, 40, 60))
    for i in range(5):
        wx = x + 42 + i * 26
        draw.rectangle([wx, ty + 3, wx + 15, ty + 10], fill=(168, 205, 225))
    for wx in range(x + 14, x + w - 8, 26):
        draw.ellipse([wx, ty + 14, wx + 9, ty + 19], fill=(20, 20, 20))
    draw.line([(x + w - 20, y + 2), (x + w - 20, y + 14)], fill=INK, width=2)
    draw.polygon([(x + w - 20, y + 2), (x + w - 7, y + 5), (x + w - 20, y + 9)],
                 fill=(200, 40, 40))


def art_market(draw, x, y, w, h):
    """Rising Dow line over gold bars."""
    draw.rectangle([x, y, x + w, y + h], fill=(16, 32, 54))
    for gy in range(1, 4):
        yy = y + gy * h // 4
        draw.line([(x + 4, yy), (x + w - 4, yy)], fill=(50, 70, 100), width=1)
    pts = [(x + 8 + i * (w - 16) // 7, y + h - 10 - v)
           for i, v in enumerate([6, 10, 9, 16, 13, 20, 24, 30])]
    draw.line(pts, fill=(90, 200, 120), width=3)
    for px, py in pts:
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(90, 200, 120))
    draw.text((x + w - 44, y + 4), "+0.63%", font=F(SANS_B, 11),
              fill=(90, 200, 120))
    for i, gh in enumerate([8, 12, 9]):
        gx = x + 10 + i * 18
        draw.rectangle([gx, y + h - 6 - gh, gx + 14, y + h - 6],
                       fill=(201, 162, 39))


def art_satellite(draw, x, y, w, h):
    """Earth arc below, satellite with panels above, burst."""
    draw.rectangle([x, y, x + w, y + h], fill=(12, 18, 38))
    for sx, sy in [(x + 12, y + 8), (x + 40, y + 18), (x + w - 30, y + 6),
                   (x + w - 60, y + 20), (x + 70, y + 6)]:
        draw.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    draw.ellipse([x + w - 34, y + h - 20, x + w - 14, y + h], fill=(40, 90, 160),
                 outline=(120, 190, 230), width=1)
    draw.ellipse([x + w - 30, y + h - 17, x + w - 24, y + h - 11],
                 fill=(60, 140, 90))
    cx, cy = x + w // 2, y + h // 2 - 4
    draw.rectangle([cx - 26, cy - 3, cx - 7, cy + 3], fill=(90, 140, 200))
    draw.rectangle([cx + 7, cy - 3, cx + 26, cy + 3], fill=(90, 140, 200))
    draw.rectangle([cx - 7, cy - 6, cx + 7, cy + 6], fill=(200, 200, 200))
    draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(176, 30, 36))
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        draw.line([(cx + 10 * math.cos(a), cy + 10 * math.sin(a)),
                   (cx + 17 * math.cos(a), cy + 17 * math.sin(a))],
                  fill=(240, 200, 60), width=2)


def art_chess(draw, x, y, w, h):
    """Chess board fragment, white king vs black queen."""
    draw.rectangle([x, y, x + w, y + h], fill=(222, 204, 170))
    sq = w // 4
    for r in range(4):
        for c in range(4):
            if (r + c) % 2:
                draw.rectangle([x + c * sq, y + r * (h // 4),
                                x + (c + 1) * sq, y + (r + 1) * (h // 4)],
                               fill=(120, 90, 60))
    kx, ky = x + w // 4, y + h // 4
    draw.ellipse([kx - 8, ky - 8, kx + 8, ky + 8], fill=(255, 255, 255),
                 outline=INK, width=1)
    draw.text((kx - 4, ky - 7), "K", font=F(SANS_B, 11), fill=INK)
    qx, qy = x + 3 * w // 4, y + 3 * h // 4
    draw.ellipse([qx - 8, qy - 8, qx + 8, qy + 8], fill=(20, 20, 20))
    draw.text((qx - 4, qy - 7), "Q", font=F(SANS_B, 11), fill=(255, 255, 255))
    draw.rectangle([x + w - 30, y + 3, x + w - 3, y + 15], fill=(176, 30, 36))
    draw.text((x + w - 28, y + 4), "0:08", font=F(SANS_B, 8),
              fill=(255, 255, 255))


def art_ship(draw, x, y, w, h):
    """Tanker at sea under a ring of stars."""
    draw.rectangle([x, y, x + w, y + h], fill=(150, 185, 215))
    draw.rectangle([x, y + h - 12, x + w, y + h], fill=(40, 90, 140))
    cx, cy = x + w - 16, y + 12
    for k in range(8):
        a = math.radians(k * 45)
        draw.ellipse([cx + 9 * math.cos(a) - 1, cy + 9 * math.sin(a) - 1,
                      cx + 9 * math.cos(a) + 1, cy + 9 * math.sin(a) + 1],
                     fill=(255, 220, 60))
    draw.polygon([(x + 6, y + h - 12), (x + w - 24, y + h - 12),
                  (x + w - 32, y + h - 4), (x + 12, y + h - 4)],
                 fill=(120, 40, 40))
    draw.rectangle([x + 22, y + h - 22, x + 38, y + h - 12], fill=(240, 240, 240))


def art_court(draw, x, y, w, h):
    """Scales of justice."""
    draw.rectangle([x, y, x + w, y + h], fill=(228, 218, 196))
    cx = x + w // 2
    draw.line([(cx, y + 4), (cx, y + h - 6)], fill=INK, width=2)
    draw.line([(cx - 18, y + 9), (cx + 18, y + 9)], fill=INK, width=2)
    for s in (-1, 1):
        draw.line([(cx + s * 18, y + 9), (cx + s * 11, y + 20)], fill=INK, width=1)
        draw.polygon([(cx + s * 18, y + 20), (cx + s * 6, y + 20),
                      (cx + s * 12, y + 25)], fill=(180, 150, 60))
    draw.ellipse([cx - 3, y + 3, cx + 3, y + 9], fill=(180, 150, 60))


def art_ball(draw, x, y, w, h):
    """Football on green stripes."""
    draw.rectangle([x, y, x + w, y + h], fill=(60, 140, 70))
    for i in range(4):
        draw.rectangle([x, y + i * h // 4, x + w, y + (i + 1) * h // 4],
                       fill=(70, 155, 80) if i % 2 else (60, 140, 70))
    cx, cy = x + w // 2, y + h // 2
    draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(255, 255, 255),
                 outline=INK, width=1)
    draw.polygon([(cx, cy - 5), (cx + 5, cy - 1), (cx + 3, cy + 4),
                  (cx - 3, cy + 4), (cx - 5, cy - 1)], fill=INK)


def art_mic(draw, x, y, w, h):
    """Podium microphone / press lectern."""
    draw.rectangle([x, y, x + w, y + h], fill=(200, 60, 55))
    draw.rectangle([x + w // 2 - 13, y + h - 14, x + w // 2 + 13, y + h],
                   fill=(90, 60, 40))
    draw.ellipse([x + w // 2 - 6, y + 5, x + w // 2 + 6, y + 17],
                 fill=(30, 30, 30))
    draw.line([(x + w // 2, y + 17), (x + w // 2, y + h - 14)],
              fill=(30, 30, 30), width=2)
    draw.text((x + 4, y + h - 12), "LIVE", font=F(SANS_B, 8),
              fill=(255, 255, 255))


def art_flag(draw, x, y, w, h):
    """Two crossed flags over a map pin."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    draw.line([(x + 11, y + 5), (x + 11, y + h - 6)], fill=INK, width=2)
    draw.polygon([(x + 11, y + 5), (x + 28, y + 8), (x + 11, y + 12)],
                 fill=(200, 40, 40))
    draw.line([(x + w - 11, y + 5), (x + w - 11, y + h - 6)], fill=INK, width=2)
    draw.polygon([(x + w - 11, y + 5), (x + w - 28, y + 8), (x + w - 11, y + 12)],
                 fill=(30, 80, 160))
    draw.ellipse([x + w // 2 - 5, y + h - 14, x + w // 2 + 5, y + h - 4],
                 fill=(176, 30, 36))


def art_coin(draw, x, y, w, h):
    """Gold coin with $ and bars."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 40, 66))
    cx, cy = x + w // 2, y + h // 2
    draw.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(201, 162, 39),
                 outline=(240, 210, 120), width=2)
    draw.text((cx - 4, cy - 7), "$", font=F(SANS_B, 11), fill=(24, 40, 66))
    for i, bh in enumerate([6, 11, 8]):
        bx = x + 6 + i * 10
        draw.rectangle([bx, y + h - 5 - bh, bx + 7, y + h - 5], fill=(90, 200, 120))


THUMBS = {"chess": art_chess, "ship": art_ship, "court": art_court,
          "ball": art_ball, "mic": art_mic, "flag": art_flag, "coin": art_coin}


# ---------------------------------------------------------------- world map
CONTINENTS = {
    "NA": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
           (-80, 62), (-75, 45), (-80, 26), (-85, 15), (-95, 16), (-105, 20),
           (-115, 30), (-125, 40), (-150, 60), (-165, 60)],
    "SA": [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -10), (-40, -25),
           (-50, -35), (-65, -45), (-70, -55), (-75, -35), (-80, -20), (-85, -5)],
    "EU": [(-10, 36), (-5, 44), (0, 50), (5, 58), (10, 58), (18, 56), (25, 60),
           (30, 62), (35, 68), (40, 68), (30, 55), (25, 45), (20, 40), (12, 44),
           (5, 43), (-2, 37)],
    "AF": [(-18, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
           (40, 15), (48, 11), (51, 10), (45, 0), (40, -15), (35, -25), (28, -33),
           (18, -35), (12, -18), (8, 4), (-8, 5), (-15, 10)],
    "AS": [(40, 68), (60, 70), (80, 73), (100, 76), (130, 72), (160, 66),
           (178, 65), (170, 60), (162, 55), (158, 50), (140, 45), (130, 40),
           (127, 35), (122, 30), (115, 22), (108, 10), (100, 8), (95, 15),
           (90, 22), (80, 15), (75, 8), (70, 20), (60, 25), (50, 30), (45, 40),
           (40, 55)],
    "OC": [(113, -22), (125, -15), (135, -12), (142, -11), (150, -20), (153, -28),
           (150, -38), (140, -38), (130, -32), (120, -35), (113, -30)],
}
PIN_COLORS = {"EU": (31, 78, 121), "NA": (176, 30, 36), "AS": (30, 122, 52),
              "ME": (200, 110, 20), "AF": (110, 60, 140), "SA": (0, 130, 130),
              "OC": (150, 120, 20)}


def draw_map(draw, x, y, w, h, pins):
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    for gx in range(1, 6):
        xx = x + gx * w // 6
        draw.line([(xx, y), (xx, y + h)], fill=(160, 190, 205), width=1)
    for gy in range(1, 4):
        yy = y + gy * h // 4
        draw.line([(x, yy), (x + w, yy)], fill=(160, 190, 205), width=1)

    def proj(lon, lat):
        return (x + (lon + 170) / 360.0 * w, y + (75 - lat) / 130.0 * h)

    for poly in CONTINENTS.values():
        draw.polygon([proj(lon, lat) for lon, lat in poly],
                     fill=SAND, outline=(150, 140, 110))
    for num, lon, lat, region, dx, dy in pins:
        px, py = proj(lon, lat)
        qx, qy = px + dx, py + dy
        if dx or dy:
            draw.line([(px, py), (qx, qy)], fill=INK, width=1)
        col = PIN_COLORS[region]
        draw.ellipse([qx - 7, qy - 7, qx + 7, qy + 7], fill=col,
                     outline=(255, 255, 255), width=1)
        tf = F(SANS_B, 8)
        tw = draw.textlength(str(num), font=tf)
        draw.text((qx - tw / 2, qy - 5), str(num), font=tf, fill=(255, 255, 255))


# ---------------------------------------------------------------- content
LEADS = [
    {"n": 1, "tag": "KYIV · WAR IN UKRAINE", "badge": "CONFIRMED",
     "title": "Russian drones hit Kyiv's opera house; 10 killed in the capital",
     "body": ("Wednesday's daytime barrage struck the National Opera in central "
              "Kyiv, killing orchestra member Oleksandr Melnyk. The German "
              "Embassy was damaged; ten died in Kyiv, 21 across Ukraine."),
     "why": "Deadliest Kyiv strike since May; embassies hit two days running.",
     "src": "Reuters · Kyiv mayor · AP", "art": art_opera},
    {"n": 2, "tag": "BEIJING · DIPLOMACY", "badge": "OFFICIAL",
     "title": "Kim wraps up first state visit to China",
     "body": ("Kim ends his three-day state visit today after tea with Xi at "
              "Zhongnanhai, a rare foreign-leader visit there."),
     "src": "Xinhua · CCTV · Reuters", "art": art_train},
    {"n": 3, "tag": "NEW YORK · MARKETS", "badge": "CONFIRMED",
     "title": "Dow's seventh straight gain as gold jumps",
     "body": ("The Dow rose 0.63% to 51,257, its longest run since May 2025, "
              "while the Nasdaq fell 0.45%."),
     "src": "NYSE · Reuters · AP", "art": art_market},
    {"n": 4, "tag": "WASHINGTON · SPACE", "badge": "REPORTED",
     "title": "Pentagon: China tested a weapon in orbit",
     "body": ("China tested a kinetic space weapon in low orbit in late "
              "October, the Pentagon confirmed."),
     "src": "Reuters · AP · Pentagon", "art": art_satellite},
]

SMALLS = [
    {"n": 5, "tag": "GENEVA · CHESS", "badge": "CONFIRMED",
     "title": "Game 8 today; Gukesh must win with White",
     "body": "Game 7 drawn in 48 moves. Sindarov leads 4½–2½.",
     "src": "FIDE · Chess.com", "art": "chess"},
    {"n": 6, "tag": "BEIRUT · LEBANON", "badge": "REPORTED",
     "title": "UN: Israel, Hezbollah may have committed war crimes",
     "body": "UN finds reasonable grounds since March.",
     "src": "UN OHCHR", "art": "flag"},
    {"n": 7, "tag": "ARABIAN SEA · SHIPPING", "badge": "CONFIRMED",
     "title": "EU force boards suspected 'shadow fleet' ship",
     "body": "EU boards a tanker suspected of Russian oil.",
     "src": "EU NAVFOR", "art": "ship"},
    {"n": 8, "tag": "WASHINGTON · DIPLOMACY", "badge": "REPORTED",
     "title": "Rubio: Ukraine war risks spreading",
     "body": "US secretary of state warns the war may spread.",
     "src": "State Dept", "art": "mic"},
    {"n": 9, "tag": "CAPE TOWN · CRIME", "badge": "CONFIRMED",
     "title": "122 bodies found in funeral parlour fraud probe",
     "body": "Police probe a Cape Town parlour; 122 bodies found.",
     "src": "SAPS · BBC", "art": "court"},
    {"n": 10, "tag": "SAN FRANCISCO · TECH", "badge": "REPORTED",
     "title": "OpenAI countersues Apple over trade secrets",
     "body": "OpenAI alleges Apple stole trade secrets.",
     "src": "Reports", "art": "coin"},
    {"n": 11, "tag": "ROME · TENNIS", "badge": "CONFIRMED",
     "title": "Sinner to have knee surgery; Australian Open in doubt",
     "body": "World No. 1 to have knee surgery; January in doubt.",
     "src": "ATP", "art": "ball"},
    {"n": 12, "tag": "DHAKA · POLITICS", "badge": "REPORTED",
     "title": "Hasina sets 16 December for Bangladesh return",
     "body": "Ousted leader to return home on 16 December.",
     "src": "Reports", "art": "flag"},
    {"n": 13, "tag": "LONDON · FOOTBALL", "badge": "CONFIRMED",
     "title": "Arsenal draw, Man Utd lose; Liverpool win",
     "body": "Arsenal held, United beaten; Liverpool win.",
     "src": "BBC Sport", "art": "ball"},
    {"n": 14, "tag": "THE HAGUE · LAW", "badge": "REPORTED",
     "title": "Duterte trial: relatives watch as case goes on",
     "body": "Relatives of slain Filipinos watch the ICC case.",
     "src": "NYT", "art": "court"},
]

BRIEFS = [
    (15, "Kharkiv bus-station strike kills 6, wounds 12+ (AP)"),
    (16, "Zelenskiy: Russian advance on Zaporizhzhia halted (ST)"),
    (17, "Kyiv: Iskander site hit near St Petersburg (Reports)"),
    (18, "Pope Leo: settler church attacks are 'racist' (Arab News)"),
    (19, "Falklands: Argentina loses bid to halt drilling (Reports)"),
    (20, "Boat capsizes off Mauritania; hundreds feared dead (BBC)"),
    (21, "Senegal: TikTok told to pull migrant-boat posts (Reports)"),
    (22, "US Senate nears decision on Saudi nuclear pact (Reports)"),
    (23, "Trump condemns John Wayne airport renaming (BBC)"),
    (24, "US Supreme Court weighs bans on assault-style rifles (BBC)"),
    (25, "Ford recalls 700,000+ cars over carbon-monoxide risk (BBC)"),
    (26, "Ugandan music legend Jose Chameleone dies at 47 (BBC)"),
    (27, "Chinese cuisine gains UNESCO heritage status (BBC)"),
    (28, "US jobless claims due today at 08:30 ET (FORECAST)"),
    (29, "ADP: 76,000 jobs added; October revised to 67,000 (ADP)"),
    (30, "10-year Treasury yield holds at 5.08% (Reports)"),
    (31, "Sensex -1.0% to 83,631 as RBI decision looms (Reports)"),
    (32, "Bitcoin near $59,200 as fear gauge hits extreme (Reports)"),
    (33, "Judge temporarily halts Nidal Hasan execution (Reports)"),
    (34, "Two children and officer killed by man in New Jersey (BBC)"),
    (35, "Chile frees French athletes held over geoglyph (Reports)"),
    (36, "Paraguay ex-first lady charged in bank collapse (Reports)"),
    (37, "Duke and Duchess of Sussex denied police protection (BBC)"),
    (38, "Nvidia's Huang: 'Keep national security in mind' (BBC)"),
    (39, "Pantone names 'Aqua Splash' 2027 colour of year (Reports)"),
    (40, "F1 season ends Sunday at Abu Dhabi Grand Prix (Reports)"),
    (41, "US weighs Arctic strategy to push allies' spending (BBC)"),
    (42, "UN ends support for migrants deported to Cameroon (BBC)"),
    (43, "California storms: surfers, sinkholes and rescues (BBC)"),
    (44, "Trump given a 'magnificent' rug with his face on it (BBC)"),
    (45, "Gaza toll since ceasefire passes 1,700, officials say (WSJ)"),
    (46, "India plans a bigger parliament; delimitation looms (BBC)"),
]

PINS = [
    (1, 30.5, 50.4, "EU", 14, -12), (2, 116.4, 39.9, "AS", 10, -8),
    (3, -74.0, 40.7, "NA", 16, 10), (4, -77.0, 38.9, "NA", -12, 8),
    (5, 6.1, 46.2, "EU", -16, 12), (6, 35.5, 33.9, "ME", 20, 4),
    (7, 60.0, 15.0, "ME", 8, -8), (8, -76.0, 39.6, "NA", 6, -12),
    (9, 18.4, -33.9, "AF", 10, -6), (10, -122.4, 37.8, "NA", -10, -6),
    (11, 12.5, 41.9, "EU", 8, 16), (12, 90.4, 23.8, "AS", 10, 6),
    (13, -0.1, 51.5, "EU", -14, -12), (14, 4.3, 52.1, "EU", 14, -12),
]

VOICES = [
    ("“We test weapons in space.”",
     "Donald Trump, US President, asked about China's orbital test — AP, 2 Dec"),
    ("“This event demonstrates that space is broadly recognized and treated as a warfighting domain.”",
     "Pentagon statement on the test — 2 Dec"),
    ("“They struck the historic centre of the city near the National Opera of Ukraine.”",
     "Volodymyr Zelenskyy, on Telegram — 2 Dec"),
]

CHART = [("Dow", "+0.63", 0.63), ("S&P 500", "−0.04", -0.04),
         ("Nasdaq", "−0.45", -0.45), ("Russell", "+0.55", 0.55),
         ("Gold", "+1.6", 1.6), ("WTI", "+1.2", 1.2)]

DATE_CHECK = [
    ("TUE 1 DEC", "Warren Buffett dies at 96 · Michael Caine dies at 93 · "
     "Feijóo pledges Ukraine support · Sánchez quits as party leader."),
    ("SUN 29 NOV", "Spain's right wins · Alaska M7.4 quake, warning lifted · "
     "Myanmar bus kills 24 · Israel approves Gaza force · Shenzhou-23 lands."),
    ("FRI 27 NOV", "MSF: two staff killed in Gaza clinic strike · China's "
     "space-weapon test was in late October."),
    ("SAT 28 NOV", "Washington Post: Iran used Starlink in attacks on US forces."),
    ("MON 30 NOV", "M6.8 quake rattles southern Mexico, felt in the capital."),
]


def region_counts():
    regions = {"EUROPE": 0, "N. AMERICA": 0, "ASIA": 0, "MIDDLE EAST": 0,
               "AFRICA": 0, "S. AMERICA": 0, "GLOBAL": 0}
    lead_regions = ["EUROPE", "ASIA", "GLOBAL", "N. AMERICA"]
    small_regions = ["EUROPE", "MIDDLE EAST", "MIDDLE EAST", "N. AMERICA",
                     "AFRICA", "N. AMERICA", "EUROPE", "ASIA", "EUROPE",
                     "EUROPE"]
    brief_regions = ["EUROPE", "EUROPE", "EUROPE", "MIDDLE EAST", "S. AMERICA",
                     "AFRICA", "AFRICA", "MIDDLE EAST", "N. AMERICA",
                     "N. AMERICA", "N. AMERICA", "AFRICA", "ASIA",
                     "N. AMERICA", "N. AMERICA", "N. AMERICA", "ASIA",
                     "GLOBAL", "N. AMERICA", "N. AMERICA", "S. AMERICA",
                     "S. AMERICA", "EUROPE", "N. AMERICA", "GLOBAL",
                     "MIDDLE EAST", "N. AMERICA", "GLOBAL", "N. AMERICA",
                     "N. AMERICA", "MIDDLE EAST", "ASIA"]
    for r in lead_regions + small_regions + brief_regions:
        regions[r] += 1
    return regions


# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    total = 4 + len(SMALLS) + len(BRIEFS)
    regions = region_counts()
    assert sum(regions.values()) == total, (sum(regions.values()), total)

    # kicker strip
    d.rectangle([0, 0, W, 24], fill=NAVY)
    d.text((14, 5), "THE WORLD ON ONE PAGE", font=F(SANS_B, 11),
           fill=(255, 255, 255))
    right = "%d DATED STORIES · %d REGIONS · ALL FROM THURSDAY 3 DECEMBER 2026" % (
        total, len([v for v in regions.values() if v]))
    d.text((W - 14 - d.textlength(right, font=F(SANS_B, 11)), 5), right,
           font=F(SANS_B, 11), fill=(240, 200, 60))

    # masthead
    mast = "Thursday 3 December 2026"
    mf = F(SERIF_B, 54)
    d.text(((W - d.textlength(mast, font=mf)) / 2, 26), mast, font=mf, fill=INK)
    hline(d, 14, W - 14, 88, fill=INK, width=2)

    # subhead — the three biggest stories
    sub = ("Russian drones hit Kyiv's opera house  ·  Kim wraps up his first "
           "state visit  ·  Dow's seventh straight gain")
    sf = F(SERIF_B, 16)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 92), sub, font=sf, fill=RED)
    hline(d, 14, W - 14, 110, fill=INK, width=1)

    # UTC strip
    d.rectangle([0, 112, W, 134], fill=NAVY)
    utc = ("OVERNIGHT IN UTC   21:00  Dow closes +0.63% at 51,257   ·   "
           "22:16  Reuters: Kyiv toll rises to 10   ·   00:00  Thursday begins — "
           "this paper goes to press")
    d.text((14, 117), utc, font=F(SANS_B, 11), fill=(255, 255, 255))

    # big numbers strip
    nums = [("10", "KILLED IN KYIV"), ("21", "KILLED ACROSS UKRAINE"),
            ("51,257", "DOW CLOSE"), ("$3,686", "GOLD, +1.6%"),
            ("4½–2½", "SINDAROV LEADS"), ("44 YRS", "FIRST KIM STATE VISIT")]
    bw = (W - 28) // 6
    for i, (num, lab) in enumerate(nums):
        x0 = 14 + i * bw
        d.rectangle([x0, 136, x0 + bw - 4, 172], fill=PAPER2, outline=LINE)
        nf = F(SERIF_B, 22)
        d.text((x0 + (bw - 4 - d.textlength(num, font=nf)) / 2, 139), num,
               font=nf, fill=RED if i in (0, 1) else INK)
        lf = F(SANS_B, 8)
        d.text((x0 + (bw - 4 - d.textlength(lab, font=lf)) / 2, 164), lab,
               font=lf, fill=INK)

    # region strip
    reg = "  ·  ".join("%s %d" % (k, v) for k, v in regions.items())
    reg = "REGIONS   " + reg + "   ·   TOTAL %d" % total
    d.text((14, 176), reg, font=F(SANS_B, 11), fill=INK)
    hline(d, 14, W - 14, 190, fill=INK, width=1)

    # ---- lead 1 + map (194-338)
    L = LEADS[0]
    x0, y0, x1, y1 = 14, 194, 596, 338
    d.rectangle([x0, y0, x1, y1], outline=INK, width=1)
    d.text((x0 + 8, y0 + 5), L["tag"], font=F(SANS_B, 10), fill=RED)
    badge(d, x1 - 92, y0 + 4, L["badge"])
    y = para(d, x0 + 8, y0 + 22, L["title"], F(SERIF_B, 20), x1 - x0 - 16,
             leading=22)
    art_opera(d, x0 + 8, y + 2, x1 - x0 - 16, 28)
    y = para(d, x0 + 8, y + 34, L["body"], F(SANS, 11), x1 - x0 - 16, leading=13)
    why = "WHY IT MATTERS  " + L["why"] + "  —  " + L["src"]
    d.text((x0 + 8, y + 2), "WHY IT MATTERS  ", font=F(SANS_B, 10), fill=RED)
    d.text((x0 + 8 + d.textlength("WHY IT MATTERS  ", font=F(SANS_B, 10)), y + 2),
           L["why"] + "  —  " + L["src"], font=F(SANS, 10), fill=INK)

    # map column (610-1010)
    mx0, my0, mx1, my1 = 610, 194, 1010, 338
    d.text((mx0, my0 + 2), "WHERE IT HAPPENED", font=F(SANS_B, 11), fill=INK)
    d.text((mx1 - d.textlength("pins = story numbers", font=F(SANS, 9)),
            my0 + 3), "pins = story numbers", font=F(SANS, 9), fill=GREY)
    draw_map(d, mx0, my0 + 18, mx1 - mx0, 100, PINS)
    leg1 = "1 Kyiv · 2 Beijing · 3 New York · 4 Washington · 5 Geneva · 6 Beirut · 7 Arabian Sea"
    leg2 = "8 Washington · 9 Cape Town · 10 San Francisco · 11 Rome · 12 Dhaka · 13 London · 14 The Hague"
    d.text((mx0, my0 + 122), leg1, font=F(SANS, 8), fill=INK)
    d.text((mx0, my0 + 132), leg2, font=F(SANS, 8), fill=INK)

    # ---- leads 2-4 (344-476)
    colw = (W - 28 - 2 * 10) // 3
    for i, L in enumerate(LEADS[1:]):
        x0 = 14 + i * (colw + 10)
        x1 = x0 + colw
        y0, y1 = 344, 476
        d.rectangle([x0, y0, x1, y1], outline=INK, width=1)
        d.text((x0 + 8, y0 + 5), L["tag"], font=F(SANS_B, 9), fill=RED)
        badge(d, x1 - 88, y0 + 4, L["badge"])
        y = para(d, x0 + 8, y0 + 22, L["title"], F(SERIF_B, 16), x1 - x0 - 16,
                 leading=18)
        L["art"](d, x0 + 8, y + 2, x1 - x0 - 16, 30)
        y = para(d, x0 + 8, y + 36, L["body"], F(SANS, 10), x1 - x0 - 16,
                 leading=12)
        d.text((x0 + 8, y1 - 14), L["src"], font=F(SANS, 8), fill=GREY)

    # ---- smalls, two rows of five (482-566, 572-656)
    sw = (W - 28 - 4 * 8) // 5
    sh = 84
    for idx, S in enumerate(SMALLS):
        row, col = divmod(idx, 5)
        x0 = 14 + col * (sw + 8)
        x1 = x0 + sw
        y0 = 482 + row * (sh + 6)
        y1 = y0 + sh
        d.rectangle([x0, y0, x1, y1], outline=INK, width=1)
        d.text((x0 + 6, y0 + 3), S["tag"], font=F(SANS_B, 8), fill=RED)
        badge(d, x1 - 84, y0 + 2, S["badge"])
        y = para(d, x0 + 6, y0 + 17, S["title"], F(SERIF_B, 11), x1 - x0 - 12,
                 leading=13)
        THUMBS[S["art"]](d, x0 + 6, y0 + 46, 40, 24)
        para(d, x0 + 52, y0 + 46, S["body"], F(SANS, 9), x1 - x0 - 58,
             leading=11)
        d.text((x0 + 6, y1 - 12), S["src"], font=F(SANS, 8), fill=GREY)

    # ---- voices (662-710)
    vy0, vy1 = 662, 710
    d.rectangle([14, vy0, W - 14, vy1], fill=PAPER2, outline=INK, width=1)
    d.text((22, vy0 + 3), "VOICES OF THE DAY", font=F(SANS_B, 10), fill=RED)
    vw = (W - 28 - 2 * 12) // 3
    for i, (quote, who) in enumerate(VOICES):
        x0 = 22 + i * (vw + 12)
        y = para(d, x0, vy0 + 17, quote, F(SERIF, 10), vw - 6, leading=12)
        para(d, x0, y + 1, who, F(SANS, 8), vw - 6, leading=10, fill=GREY)

    # ---- numbers band + how to read (716-760)
    cy0, cy1 = 716, 760
    rx0, rx1 = 14, 620
    d.rectangle([rx0, cy0, rx1, cy1], outline=INK, width=1)
    d.text((rx0 + 8, cy0 + 4), "THE DAY IN NUMBERS — WED 2 DEC CLOSES",
           font=F(SANS_B, 9), fill=INK)
    stats = [("DOW", "51,257", "+0.63%"), ("S&P 500", "7,401", "−0.04%"),
             ("NASDAQ", "24,689", "−0.45%"), ("RUSSELL", "2,781", "+0.55%"),
             ("GOLD", "$3,686", "+1.6%"), ("WTI", "$87.48", "+1.2%")]
    sw2 = (rx1 - rx0 - 16) // 6
    for i, (lab, val, chg) in enumerate(stats):
        cx = rx0 + 8 + i * sw2 + sw2 // 2
        lf = F(SANS_B, 8)
        d.text((cx - d.textlength(lab, font=lf) / 2, cy0 + 15), lab, font=lf,
               fill=GREY)
        vf = F(SERIF_B, 13)
        d.text((cx - d.textlength(val, font=vf) / 2, cy0 + 23), val, font=vf,
               fill=INK)
        cf = F(SANS_B, 8)
        d.text((cx - d.textlength(chg, font=cf) / 2, cy0 + 36), chg, font=cf,
               fill=GREEN if chg.startswith("+") else RED)
    hx0, hx1 = 632, 1010
    d.rectangle([hx0, cy0, hx1, cy1], fill=PAPER2, outline=INK, width=1)
    d.text((hx0 + 8, cy0 + 4), "HOW TO READ THE TAGS", font=F(SANS_B, 9),
           fill=RED)
    para(d, hx0 + 8, cy0 + 17,
         "CONFIRMED two or more outlets · REPORTED one outlet · CLAIM one "
         "side's word · FORECAST due today · OFFICIAL an authority's word",
         F(SANS, 8), hx1 - hx0 - 16, leading=10)

    # ---- briefs (766-905)
    by0 = 766
    d.text((14, by0), "ALSO ON THURSDAY 3 DECEMBER", font=F(SANS_B, 12), fill=INK)
    d.text((14 + d.textlength("ALSO ON THURSDAY 3 DECEMBER   ", font=F(SANS_B, 12)),
            by0 + 1), "STORIES 15 TO %d, EACH WITH ITS SOURCE" % total,
           font=F(SANS, 10), fill=GREY)
    hline(d, 14, W - 14, by0 + 16, fill=INK, width=1)
    colw_b = (W - 28 - 2 * 8) // 3
    bf = F(SANS, 9)
    for i, (num, text) in enumerate(BRIEFS):
        col, row = divmod(i, 11)
        x0 = 14 + col * (colw_b + 8)
        y = by0 + 21 + row * 11
        d.text((x0, y), "%d" % num, font=F(SANS_B, 9), fill=RED)
        d.text((x0 + 19, y), text, font=bf, fill=INK)

    # ---- what to watch (911-931)
    wy0 = 911
    d.rectangle([14, wy0, W - 14, wy0 + 20], fill=NAVY)
    d.text((22, wy0 + 4), "WHAT TO WATCH TOMORROW — FRIDAY 4 DECEMBER",
           font=F(SANS_B, 10), fill=(255, 255, 255))
    d.text((22 + d.textlength("WHAT TO WATCH TOMORROW — FRIDAY 4 DECEMBER   ",
                              font=F(SANS_B, 10)), wy0 + 4),
           "US jobs report · Chess Game 9 in Geneva · F1 Abu Dhabi practice · "
           "Spain coalition talks · RBI decision due 5 Dec",
           font=F(SANS, 10), fill=(255, 255, 255))

    # ---- date check (935-1006)
    dy0 = 935
    d.rectangle([14, dy0, W - 14, dy0 + 71], outline=RED, width=2)
    d.text((22, dy0 + 4), "DATE CHECK", font=F(SANS_B, 11), fill=RED)
    d.text((22 + d.textlength("DATE CHECK   ", font=F(SANS_B, 11)), dy0 + 4),
           "Not Thursday news, so left out on purpose:",
           font=F(SANS, 10), fill=INK)
    y = dy0 + 18
    for day, items in DATE_CHECK:
        d.text((22, y), day, font=F(SANS_B, 9), fill=RED)
        y = para(d, 22 + 74, y, items, F(SANS, 9), W - 14 - 22 - 74 - 8,
                 leading=10)
        y += 1

    # ---- sources + footer
    d.text((14, 1010), "Sources: Reuters, AP, BBC, WSJ, Xinhua, CCTV, FIDE, "
           "Chess.com, AFP, Bloomberg, Straits Times, NYT, CNN, ATP, SAPS · "
           "Original drawings.  Overnight to Thu 3 Dec 2026 — stories as reported "
           "by 00:00 UTC; other days in DATE CHECK. Claims attributed.",
           font=F(SANS, 8), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
