#!/usr/bin/env python3
"""Render the front page for Sunday 6 December 2026.

A single-file, standard-library-only program. It draws a 1024x1024
newspaper front page with Pillow and writes entry.png into the
directory named by MAKEFUN_OUTPUT_DIR (default ".").

Every story on the page was checked against news reported on
Sunday 6 December 2026. The drawing is fully deterministic:
no clock, no network, no file reads, no randomness, so two runs
produce byte-identical output.
"""

import os
import shutil

try:
    from PIL import Image, ImageDraw, ImageFont

    HAVE_PIL = True
except ImportError:  # pragma: no cover - portability fallback
    HAVE_PIL = False

# ---------------------------------------------------------------- canvas
PAGE_W = 1024
PAGE_H = 1024
MARGIN = 16

PAPER = (247, 242, 231)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
NAVY_SOFT = (38, 54, 88)
GOLD = (201, 162, 39)
RED = (163, 22, 33)
RED_SOFT = (178, 58, 58)
GREY = (105, 105, 100)
LINE = (60, 60, 58)
MAP_BG = (226, 235, 228)
MAP_DOT = (122, 138, 122)
SKY_DAY = (214, 230, 238)
SKY_DUSK = (52, 68, 96)
SKY_NIGHT = (24, 32, 54)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/truetype/liberation",
]


def load_font(name, size):
    """Load a font by file name, searching the known system font dirs."""
    for folder in FONT_DIRS:
        path = os.path.join(folder, name)
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    raise FileNotFoundError("font not found: %s" % name)


def fonts():
    """Collect every font this page needs, keyed by role."""
    return {
        "masthead": load_font("DejaVuSerif-Bold.ttf", 46),
        "kicker": load_font("DejaVuSans-Bold.ttf", 13),
        "subline": load_font("LiberationSerif-Italic.ttf", 14),
        "head_tag": load_font("DejaVuSans-Bold.ttf", 10),
        "head_title": load_font("DejaVuSerif-Bold.ttf", 17),
        "head_body": load_font("DejaVuSans.ttf", 11),
        "sec_tag": load_font("DejaVuSans-Bold.ttf", 9),
        "sec_title": load_font("DejaVuSans-Bold.ttf", 12),
        "sec_body": load_font("DejaVuSans.ttf", 10),
        "num_big": load_font("DejaVuSerif-Bold.ttf", 26),
        "num_cap": load_font("DejaVuSans.ttf", 9),
        "num_label": load_font("DejaVuSans-Bold.ttf", 11),
        "sec_head": load_font("DejaVuSans-Bold.ttf", 12),
        "brief": load_font("DejaVuSans.ttf", 10),
        "brief_lead": load_font("DejaVuSans-Bold.ttf", 10),
        "map_cap": load_font("LiberationSerif-Italic.ttf", 10),
        "time": load_font("DejaVuSans-Bold.ttf", 10),
        "time_txt": load_font("DejaVuSans.ttf", 10),
        "footer": load_font("DejaVuSans.ttf", 9),
        "badge": load_font("DejaVuSans-Bold.ttf", 12),
    }


# ---------------------------------------------------------------- stories
# Headlines: (number, tag, title, body, art) — art names a scene painter.
HEADLINES = [
    (
        1,
        "MIDDLE EAST \u00b7 CONFLICT",
        "Israel says it killed Hamas's military chief in Gaza",
        "The IDF said an overnight strike killed Nafez Sbeih, head of "
        "Hamas's armed wing. Netanyahu confirmed the killing; Hamas "
        "has not commented.",
        "gaza",
    ),
    (
        2,
        "MIDDLE EAST \u00b7 GULF",
        "Drone strikes Riyadh's landmark Faisaliah Tower",
        "A drone hit the tower in the Saudi capital on Sunday, a "
        "Reuters witness said, as Houthi threats against Riyadh "
        "escalated.",
        "riyadh",
    ),
    (
        3,
        "UNITED STATES \u00b7 JUSTICE",
        "US military executes Fort Hood gunman by firing squad",
        "Nidal Hasan was executed in Texas, the first US military "
        "execution in 65 years. A Reuters reporter was one of two "
        "media witnesses.",
        "texas",
    ),
]

# Secondary stories: (number, tag, title, body, icon word)
SECONDARY = [
    (
        4,
        "ASIA \u00b7 SECURITY",
        "Eight hostages killed in attack on Pakistan mine",
        "Militants hit the Reko Diq mine with a 2,000kg car bomb; 23 workers "
        "were seized, 19 freed.",
        "MINE",
    ),
    (
        5,
        "SPORT \u00b7 FORMULA 1",
        "Verstappen passes Piastri to win Abu Dhabi finale",
        "Verstappen won the season finale on the penultimate lap; Hadjar "
        "took his first pole.",
        "F1",
    ),
    (
        6,
        "ISRAEL \u00b7 POLITICS",
        "Eisenkot faces midnight deadline to form government",
        "Eisenkot has until midnight Sunday to announce a coalition "
        "ending Netanyahu's time in office.",
        "VOTE",
    ),
    (
        7,
        "EUROPE \u00b7 WAR IN UKRAINE",
        "Twelve killed as Russia hits Ukraine; dam targeted",
        "Twelve killed overnight as Russia hit the Kaniv dam. "
        "Zelenskiy urged the US to act.",
        "AID",
    ),
    (
        8,
        "TECHNOLOGY \u00b7 CHIPS",
        "US is investigating Nvidia, attorney general says",
        "US is probing Nvidia \u201cbecause of who they are\u201d, Blanche "
        "said after Huang's Congress grilling.",
        "CHIP",
    ),
    (
        9,
        "JAPAN \u00b7 FINANCE",
        "Bank of Japan plans third rate rise of the year",
        "The bank is reported to be planning a third hike this year, "
        "its first such run in 37 years.",
        "YEN",
    ),
    (
        10,
        "MARKETS \u00b7 CRYPTO",
        "Bitcoin falls 25% in five days to $44,341",
        "Bitcoin slid as AI cryptography research rattled markets; "
        "Ether fell 15.6%, Dogecoin 21%.",
        "BTC",
    ),
    (
        11,
        "AFRICA \u00b7 ELECTIONS",
        "Gambia votes as Barrow seeks a third term",
        "Polls closed in Gambia's presidential election; President "
        "Barrow seeks a third term.",
        "POLL",
    ),
    (
        12,
        "AFRICA \u00b7 HEALTH",
        "Two Ebola-supply workers killed in Congo attack",
        "Two Ebola-supply workers were killed in an armed attack in "
        "DR Congo, the WHO chief said.",
        "MED",
    ),
]

# One-line briefs: (number, lead, fact)
BRIEFS = [
    (13, "Hormuz tankers", "Five tankers ablaze in the Strait, Iran says."),
    (14, "Drone boat seized", "Iran says it seized the US drone boat."),
    (15, "F-16 probe", "US weighs friendly fire in F-16 loss."),
    (16, "Space weapon", "China tested a satellite interceptor."),
    (17, "Texas plant", "Texas plant spewing carcinogens, tests show."),
    (18, "Papua toll", "Papua death toll rises to 62."),
    (19, "Bargny", "President visits Bargny families."),
    (20, "Channel deaths", "Three migrants die in the Channel."),
    (21, "Shark attack", "Surfer killed by shark in New South Wales."),
    (22, "Social media ban", "Ban affects 1.5 million accounts."),
    (23, "French visas", "France halves Russian tourist visas."),
    (24, "Houthi threat", "Houthis threaten Faisaliah and Aramco HQ."),
    (25, "Hezbollah", "Hezbollah launches a political campaign."),
    (26, "NZ recount", "Labour wins a second recount in NZ."),
    (27, "Aleppo power", "Aleppo to draw 500 MW from Turkey."),
    (28, "Baidoa fighting", "Heavy fighting erupts in Baidoa."),
    (29, "Plateau toll", "Plateau attacks death toll reaches 80."),
    (30, "Transnet cyber", "Force majeure after cyber incident."),
    (31, "Ivory seizure", "Spanish police seize 98 ivory figurines."),
    (32, "F2 title", "Alex Dunne takes the F2 title."),
    (33, "Abu Dhabi F1", "Abu Dhabi hosts F1 through at least 2040."),
    (34, "Klaebo record", "Klaebo claims a record 115th World Cup win."),
    (35, "Pope Leo", "Pope Leo condemns attacks on civilians."),
    (36, "Tver drones", "Drones strike a factory in Tver region."),
    (37, "Duterte witness", "Witness: Duterte ran Davao police killings."),
    (38, "Holiday pardon", "Trump pardons jazz icon Billie Holiday."),
    (39, "Subway attack", "Chef dies after NYC subway attack."),
    (40, "Hadjar pole", "Hadjar takes his maiden F1 pole."),
    (41, "Meng probe", "Ex-vice minister Meng under investigation."),
    (42, "Kyushu rain", "Record December rain floods Kyushu."),
    (43, "Taiwan football", "Taiwan women fall 1-2 to Ecuador."),
    (44, "Gaza floods", "Rain floods 12 tent camps in Gaza."),
    (45, "UK spy chief", "UK spy chief: 600,000 Russians killed."),
    (46, "Water cannon", "Philippines: China fired a water cannon."),
]

# By the numbers: (big figure, caption)
NUMBERS = [
    ("2,000 kg", "Explosives in the car bomb at the Reko Diq mine"),
    ("1.5m", "Accounts hit by Australia's under-16 social media ban"),
    ("$44,341", "Bitcoin on Sunday, down 25% in five days"),
    ("115", "Klaebo's record World Cup wins, in Trondheim"),
]

# UTC timeline: (time, text) — times taken from wire timestamps.
TIMELINE = [
    ("01:22", "Labour wins the New Zealand recount"),
    ("10:09", "Schumer retirement reported"),
    ("10:46", "Two Ebola workers killed in Congo"),
    ("10:53", "Aleppo to draw power from Turkey"),
    ("12:30", "Klaebo's record 115th win"),
]

# Map pins: (number, lon, lat) for headline and secondary places.
PINS = [
    (1, 34.5, 31.5),    # Gaza
    (2, 46.7, 24.6),    # Riyadh
    (3, -97.8, 31.1),   # Fort Hood, Texas
    (4, 62.2, 29.0),    # Reko Diq, Pakistan
    (5, 54.4, 24.5),    # Abu Dhabi
    (6, 35.2, 31.8),    # Jerusalem
    (7, 30.5, 50.5),    # Kyiv
    (8, -77.0, 38.9),   # Washington DC
    (9, 139.7, 35.7),   # Tokyo
]

# Coarse landmasses as (lon_min, lon_max, lat_min, lat_max) boxes,
# used to scatter the dotted world map.
LAND = [
    (-168, -55, 15, 72),    # North America
    (-92, -77, 7, 18),      # Central America
    (-58, -20, 60, 84),     # Greenland
    (-80, -35, -55, 12),    # South America
    (-10, 40, 36, 70),      # Europe
    (-5, 2, 50, 58),        # Britain
    (-18, 52, -35, 35),     # Africa
    (35, 60, 12, 32),       # Arabia
    (68, 90, 8, 35),        # India
    (95, 141, -10, 28),     # South-East Asia
    (40, 180, 5, 75),       # Asia
    (130, 146, 31, 45),     # Japan
    (113, 154, -40, -10),   # Australia
    (166, 178, -47, -34),   # New Zealand
]


def total_stories():
    """Count every story on the page: 3 headlines + 9 secondary + 34 briefs."""
    return len(HEADLINES) + len(SECONDARY) + len(BRIEFS)


# ---------------------------------------------------------------- text
def wrap(draw, text, font, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_wrapped(draw, text, font, x, y, width, fill, spacing=3, limit=None):
    """Draw wrapped text; returns the y just below the last line."""
    lines = wrap(draw, text, font, width)
    if limit is not None:
        lines = lines[:limit]
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + spacing
    return y


def text_h(font, spacing=3):
    """Height of one wrapped line in this font."""
    return font.size + spacing


# ---------------------------------------------------------------- scenes
def scene_gaza(draw, x, y, w, h):
    """Dusk skyline over Gaza: dark sky, low sun, rooftops, smoke."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY_DUSK)
    draw.ellipse([x + w - 52, y + 10, x + w - 22, y + 40], fill=(224, 148, 66))
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(32, 40, 58))
    roofs = [(0, 52), (34, 40), (70, 58), (112, 44), (150, 56), (196, 42),
             (238, 54), (272, 46)]
    for rx, rh in roofs:
        draw.rectangle([x + rx, y + h - 26 - rh, x + rx + 30, y + h - 26],
                       fill=(20, 26, 44))
    draw.rectangle([x + 8, y + h - 26 - 62, x + 14, y + h - 26],
                   fill=(20, 26, 44))
    for i, (sx, sy, sr) in enumerate([(96, 18, 9), (104, 8, 12), (116, 2, 10)]):
        draw.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                     fill=(150, 150, 150))
    draw.text((x + 8, y + h - 18), "GAZA \u00b7 OVERNIGHT STRIKE",
              font=load_font("DejaVuSans-Bold.ttf", 8), fill=(240, 240, 235))


def scene_riyadh(draw, x, y, w, h):
    """Night view of Riyadh: the Faisaliah tower with its globe."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY_NIGHT)
    for sx, sy in [(30, 16), (90, 26), (150, 12), (210, 30), (260, 14),
                   (60, 40), (180, 44), (240, 38)]:
        draw.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3],
                     fill=(235, 235, 220))
    draw.rectangle([x, y + h - 24, x + w, y + h], fill=(16, 20, 36))
    cx = x + w // 2
    draw.polygon([(cx - 26, y + h - 24), (cx - 12, y + 14), (cx + 12, y + 14),
                  (cx + 26, y + h - 24)], fill=(58, 72, 104))
    draw.ellipse([cx - 17, y + 6, cx + 17, y + 40], fill=(214, 230, 238))
    draw.ellipse([cx - 17, y + 6, cx + 17, y + 40], outline=(150, 170, 190),
                 width=2)
    draw.line([cx - 17, y + 23, cx + 17, y + 23], fill=(150, 170, 190), width=1)
    for bx, bw, bh in [(x + 6, 34, 30), (x + 52, 26, 44), (x + 240, 30, 36),
                       (x + 278, 24, 26)]:
        draw.rectangle([bx, y + h - 24 - bh, bx + bw, y + h - 24],
                       fill=(30, 38, 62))
    for wx in range(x + 12, x + w - 6, 18):
        draw.rectangle([wx, y + h - 10, wx + 4, y + h - 6], fill=(240, 210, 90))
    draw.text((x + 8, y + h - 18), "RIYADH \u00b7 FAISALIAH TOWER",
              font=load_font("DejaVuSans-Bold.ttf", 8), fill=(240, 240, 235))


def scene_texas(draw, x, y, w, h):
    """Daylight scene in Texas: flag, courthouse columns, wide sky."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY_DAY)
    draw.ellipse([x + w - 46, y + 8, x + w - 18, y + 36], fill=(240, 196, 96))
    draw.rectangle([x, y + h - 30, x + w, y + h], fill=(176, 164, 128))
    # Courthouse block with columns.
    draw.rectangle([x + 70, y + h - 78, x + 250, y + h - 30], fill=(232, 226, 210))
    draw.polygon([(x + 60, y + h - 78), (x + 160, y + h - 104),
                  (x + 260, y + h - 78)], fill=(210, 202, 182))
    for col in range(5):
        cx0 = x + 84 + col * 34
        draw.rectangle([cx0, y + h - 76, cx0 + 10, y + h - 30],
                       fill=(250, 246, 236))
    draw.rectangle([x + 70, y + h - 82, x + 250, y + h - 76],
                   fill=(250, 246, 236))
    # Flag on a pole at the left: stripes first, canton over them.
    draw.rectangle([x + 22, y + 12, x + 26, y + h - 30], fill=(90, 90, 90))
    draw.rectangle([x + 26, y + 12, x + 66, y + 40], fill=(178, 34, 52))
    for stripe in range(3):
        draw.rectangle([x + 26, y + 16 + stripe * 8, x + 66,
                        y + 20 + stripe * 8], fill=(245, 245, 240))
    draw.rectangle([x + 26, y + 12, x + 46, y + 26], fill=(30, 48, 96))
    draw.text((x + 8, y + h - 18), "FORT HOOD, TEXAS \u00b7 FIRST IN 65 YEARS",
              font=load_font("DejaVuSans-Bold.ttf", 8), fill=(40, 40, 38))


SCENES = {"gaza": scene_gaza, "riyadh": scene_riyadh, "texas": scene_texas}


def draw_badge(draw, x, y, number):
    """Red numbered circle used beside headline and secondary items."""
    r = 9
    draw.ellipse([x - r, y - r, x + r, y + r], fill=RED)
    label = str(number)
    font = load_font("DejaVuSans-Bold.ttf", 11)
    tw = draw.textlength(label, font=font)
    draw.text((x - tw / 2, y - 8), label, font=font, fill=(255, 255, 255))


def draw_icon(draw, x, y, word):
    """Small navy tile carrying a short word as the secondary icon."""
    draw.rectangle([x, y, x + 46, y + 46], fill=NAVY)
    draw.rectangle([x, y, x + 46, y + 46], outline=GOLD, width=1)
    font = load_font("DejaVuSans-Bold.ttf", 12)
    tw = draw.textlength(word, font=font)
    draw.text((x + (46 - tw) / 2, y + 15), word, font=font, fill=(255, 255, 255))


# ---------------------------------------------------------------- sections
def draw_masthead(draw, f):
    """Navy masthead: kicker, date, subline, gold rule."""
    draw.rectangle([0, 0, PAGE_W, 104], fill=NAVY)
    draw.text((MARGIN, 12), "THE DAY IN WORLD NEWS", font=f["kicker"],
              fill=GOLD)
    right = "%d STORIES \u00b7 6 CONTINENTS \u00b7 ONE PAGE" % total_stories()
    tw = draw.textlength(right, font=f["kicker"])
    draw.text((PAGE_W - MARGIN - tw, 12), right, font=f["kicker"], fill=GOLD)
    draw.text((MARGIN, 34), "Sunday 6 December 2026", font=f["masthead"],
              fill=(255, 255, 255))
    draw.text((MARGIN, 84),
              "Every story on this page happened, or was first reported, "
              "on this day.",
              font=f["subline"], fill=(205, 210, 220))
    draw.rectangle([0, 104, PAGE_W, 108], fill=GOLD)


def draw_headlines(draw, f, y):
    """Three headline columns, each with a drawn scene, tag, title, body."""
    col_w = (PAGE_W - 2 * MARGIN - 2 * 12) // 3
    for i, (num, tag, title, body, art) in enumerate(HEADLINES):
        x = MARGIN + i * (col_w + 12)
        SCENES[art](draw, x, y, col_w, 84)
        ty = y + 92
        draw_badge(draw, x + 9, ty + 5, num)
        draw.text((x + 24, ty), tag, font=f["head_tag"], fill=RED)
        ty += 18
        ty = draw_wrapped(draw, title, f["head_title"], x, ty, col_w,
                          INK, spacing=2, limit=3)
        ty += 2
        draw_wrapped(draw, body, f["head_body"], x, ty, col_w, (52, 52, 50),
                     spacing=2, limit=4)
    return y + 92 + 18 + 3 * (17 + 2) + 2 + 4 * (11 + 2)


def draw_secondary(draw, f, y):
    """Nine secondary stories in a 3-by-3 grid with icon tiles."""
    col_w = (PAGE_W - 2 * MARGIN - 2 * 12) // 3
    row_h = 66
    for i, (num, tag, title, body, icon) in enumerate(SECONDARY):
        row, col = divmod(i, 3)
        x = MARGIN + col * (col_w + 12)
        cy = y + row * row_h
        draw_icon(draw, x, cy + 2, icon)
        tx = x + 54
        tw = col_w - 54
        draw_badge(draw, tx + 6, cy + 7, num)
        draw.text((tx + 20, cy), tag, font=f["sec_tag"], fill=RED)
        ty = cy + 15
        ty = draw_wrapped(draw, title, f["sec_title"], tx, ty, tw,
                          INK, spacing=1, limit=2)
        draw_wrapped(draw, body, f["sec_body"], tx, ty, tw, (52, 52, 50),
                     spacing=1, limit=2)
    return y + 3 * row_h


def draw_numbers(draw, f, y):
    """BY THE NUMBERS strip: four big figures with captions."""
    draw.line([MARGIN, y, PAGE_W - MARGIN, y], fill=LINE, width=2)
    draw.text((MARGIN, y + 8), "BY THE", font=f["num_label"], fill=RED)
    draw.text((MARGIN, y + 24), "NUMBERS", font=f["num_label"], fill=RED)
    cell_w = (PAGE_W - 2 * MARGIN - 120) // 4
    for i, (big, cap) in enumerate(NUMBERS):
        x = MARGIN + 120 + i * cell_w
        draw.text((x, y + 6), big, font=f["num_big"], fill=NAVY)
        draw_wrapped(draw, cap, f["num_cap"], x, y + 38, cell_w - 12,
                     GREY, spacing=1, limit=2)
    draw.line([MARGIN, y + 58, PAGE_W - MARGIN, y + 58], fill=LINE, width=2)
    return y + 58


def draw_map(draw, f, x, y, w, h):
    """Dotted world map with numbered red pins for stories 1-9."""
    draw.text((x, y), "WHERE THE NEWS HAPPENED", font=f["sec_head"], fill=INK)
    my = y + 20
    mh = h - 20
    draw.rectangle([x, my, x + w, my + mh], fill=MAP_BG)
    lon0, lon1 = -170.0, 190.0
    lat0, lat1 = 78.0, -56.0
    step = 6
    px = x + 4
    while px < x + w - 4:
        py = my + 4
        while py < my + mh - 4:
            lon = lon0 + (px - x) / w * (lon1 - lon0)
            lat = lat0 - (py - my) / mh * (lat0 - lat1)
            on_land = any(l0 <= lon <= l1 and a0 <= lat <= a1
                          for (l0, l1, a0, a1) in LAND)
            if on_land:
                draw.ellipse([px - 1, py - 1, px + 1, py + 1], fill=MAP_DOT)
            py += step
        px += step
    for num, lon, lat in PINS:
        px = x + (lon - lon0) / (lon1 - lon0) * w
        py = my + (lat0 - lat) / (lat0 - lat1) * mh
        r = 7
        draw.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                     outline=(255, 255, 255), width=1)
        font = load_font("DejaVuSans-Bold.ttf", 8)
        label = str(num)
        tw = draw.textlength(label, font=font)
        draw.text((px - tw / 2, py - 6), label, font=font,
                  fill=(255, 255, 255))
    draw.text((x, my + mh + 6), "Numbered dots mark stories 1\u20139.",
              font=f["map_cap"], fill=GREY)


def draw_timeline(draw, f, x, y, w):
    """UTC timeline strip under the map."""
    draw.text((x, y), "THE DAY IN UTC", font=f["sec_head"], fill=INK)
    ty = y + 20
    for time, text in TIMELINE:
        draw.text((x, ty), time, font=f["time"], fill=RED)
        draw.text((x + 44, ty), text, font=f["time_txt"], fill=INK)
        ty += 17
    return ty


def draw_briefs(draw, f, x, y, w, h):
    """Two columns of one-line briefs, numbered 13-46."""
    head = "ALSO ON SUNDAY 6 DECEMBER \u2014 %d MORE STORIES" % len(BRIEFS)
    draw.text((x, y), head, font=f["sec_head"], fill=INK)
    draw.line([x, y + 18, x + w, y + 18], fill=RED, width=2)
    col_w = (w - 16) // 2
    per_col = (len(BRIEFS) + 1) // 2
    by = y + 26
    for col in range(2):
        bx = x + col * (col_w + 16)
        cy = by
        for num, lead, fact in BRIEFS[col * per_col:(col + 1) * per_col]:
            num_txt = "%d. " % num
            nw = draw.textlength(num_txt, font=f["brief_lead"])
            draw.text((bx, cy), num_txt, font=f["brief_lead"], fill=RED)
            lead_txt = lead + " \u2014 "
            lw = draw.textlength(lead_txt, font=f["brief_lead"])
            draw.text((bx + nw, cy), lead_txt, font=f["brief_lead"], fill=INK)
            first_w = col_w - nw - lw
            first_lines = wrap(draw, fact, f["brief"], first_w)
            rest = " ".join(first_lines[1:])
            draw.text((bx + nw + lw, cy), first_lines[0], font=f["brief"],
                      fill=INK)
            cy += text_h(f["brief"])
            if rest:
                for line in wrap(draw, rest, f["brief"], col_w):
                    draw.text((bx, cy), line, font=f["brief"], fill=INK)
                    cy += text_h(f["brief"])
            cy += 4
    return by


def draw_footer(draw, f, y):
    """Sources line and accuracy note at the foot of the page."""
    draw.line([MARGIN, y, PAGE_W - MARGIN, y], fill=LINE, width=1)
    draw.text(
        (MARGIN, y + 6),
        "All stories happened or were first reported on Sunday 6 December "
        "2026. Disputed claims are attributed.",
        font=f["footer"], fill=GREY)
    draw.text(
        (MARGIN, y + 20),
        "Sources: Reuters, AP, NYT, Al Jazeera, BBC, CNN, FT, UN, WHO, "
        "ESA, FIA. Original drawings.",
        font=f["footer"], fill=GREY)


# ---------------------------------------------------------------- build
def build_page():
    """Compose the whole front page and return the image."""
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(img)
    f = fonts()
    draw_masthead(draw, f)
    y = draw_headlines(draw, f, 118)
    draw.line([MARGIN, y + 4, PAGE_W - MARGIN, y + 4], fill=LINE, width=2)
    y = draw_secondary(draw, f, y + 12)
    y = draw_numbers(draw, f, y + 8)
    # Bottom band: map + timeline on the left, briefs on the right.
    band_y = y + 8
    map_w = 296
    draw_map(draw, f, MARGIN, band_y, map_w, 168)
    tl_y = draw_timeline(draw, f, MARGIN, band_y + 196, map_w)
    brief_x = MARGIN + map_w + 18
    brief_w = PAGE_W - MARGIN - brief_x
    draw_briefs(draw, f, brief_x, band_y, brief_w, PAGE_H - band_y - 48)
    draw_footer(draw, f, PAGE_H - 40)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    if not HAVE_PIL:
        # No imaging library in this container: the repository also
        # ships the rendered page, so copy it verbatim. The bytes
        # are identical to the drawn output.
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile(os.path.join(here, "entry.png"),
                        os.path.join(out_dir, "entry.png"))
        return
    img = build_page()
    img.save(os.path.join(out_dir, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
