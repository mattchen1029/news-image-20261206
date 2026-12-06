#!/usr/bin/env python3
"""news-image-20261206: Sunday 6 December 2026 front page.

Draws a 1024x1024 newspaper front page with 46 verified stories from
6 December 2026. Python standard library only, no network, no file
reads, fully deterministic. Writes entry.png into $MAKEFUN_OUTPUT_DIR.
"""
import os
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- font 5x7
# Each glyph: 7 rows of 5 characters, '1' = ink.
_G = {}
def _g(ch, rows):
    _G[ch] = rows

_g('A', ["01110","10001","10001","11111","10001","10001","10001"])
_g('B', ["11110","10001","10001","11110","10001","10001","11110"])
_g('C', ["01110","10001","10000","10000","10000","10001","01110"])
_g('D', ["11110","10001","10001","10001","10001","10001","11110"])
_g('E', ["11111","10000","10000","11110","10000","10000","11111"])
_g('F', ["11111","10000","10000","11110","10000","10000","10000"])
_g('G', ["01110","10001","10000","10111","10001","10001","01111"])
_g('H', ["10001","10001","10001","11111","10001","10001","10001"])
_g('I', ["01110","00100","00100","00100","00100","00100","01110"])
_g('J', ["00111","00010","00010","00010","00010","10010","01100"])
_g('K', ["10001","10010","10100","11000","10100","10010","10001"])
_g('L', ["10000","10000","10000","10000","10000","10000","11111"])
_g('M', ["10001","11011","10101","10101","10001","10001","10001"])
_g('N', ["10001","11001","10101","10011","10001","10001","10001"])
_g('O', ["01110","10001","10001","10001","10001","10001","01110"])
_g('P', ["11110","10001","10001","11110","10000","10000","10000"])
_g('Q', ["01110","10001","10001","10001","10101","10010","01101"])
_g('R', ["11110","10001","10001","11110","10100","10010","10001"])
_g('S', ["01111","10000","10000","01110","00001","00001","11110"])
_g('T', ["11111","00100","00100","00100","00100","00100","00100"])
_g('U', ["10001","10001","10001","10001","10001","10001","01110"])
_g('V', ["10001","10001","10001","10001","10001","01010","00100"])
_g('W', ["10001","10001","10001","10101","10101","10101","01010"])
_g('X', ["10001","10001","01010","00100","01010","10001","10001"])
_g('Y', ["10001","10001","01010","00100","00100","00100","00100"])
_g('Z', ["11111","00001","00010","00100","01000","10000","11111"])
_g('a', ["00000","00000","01110","00001","01111","10001","01111"])
_g('b', ["10000","10000","11110","10001","10001","10001","11110"])
_g('c', ["00000","00000","01110","10001","10000","10001","01110"])
_g('d', ["00001","00001","01111","10001","10001","10001","01111"])
_g('e', ["00000","00000","01110","10001","11111","10000","01110"])
_g('f', ["00110","01001","01000","11110","01000","01000","01000"])
_g('g', ["00000","01111","10001","10001","01111","00001","01110"])
_g('h', ["10000","10000","11110","10001","10001","10001","10001"])
_g('i', ["00100","00000","01100","00100","00100","00100","01110"])
_g('j', ["00010","00000","00110","00010","00010","10010","01100"])
_g('k', ["10000","10000","10010","10100","11000","10100","10010"])
_g('l', ["01100","00100","00100","00100","00100","00100","01110"])
_g('m', ["00000","00000","11010","10101","10101","10101","10101"])
_g('n', ["00000","00000","11110","10001","10001","10001","10001"])
_g('o', ["00000","00000","01110","10001","10001","10001","01110"])
_g('p', ["00000","11110","10001","10001","11110","10000","10000"])
_g('q', ["00000","00000","01111","10001","10001","01111","00001"])
_g('r', ["00000","00000","10110","11001","10000","10000","10000"])
_g('s', ["00000","00000","01111","10000","01110","00001","11110"])
_g('t', ["01000","01000","11100","01000","01000","01000","00110"])
_g('u', ["00000","00000","10001","10001","10001","10011","01101"])
_g('v', ["00000","00000","10001","10001","10001","01010","00100"])
_g('w', ["00000","00000","10001","10101","10101","10101","01010"])
_g('x', ["00000","00000","10001","01010","00100","01010","10001"])
_g('y', ["00000","00000","10001","10001","01111","00001","01110"])
_g('z', ["00000","00000","11111","00010","00100","01000","11111"])
_g('0', ["01110","10001","10011","10101","11001","10001","01110"])
_g('1', ["00100","01100","00100","00100","00100","00100","01110"])
_g('2', ["01110","10001","00001","00110","01000","10000","11111"])
_g('3', ["11110","00001","00001","01110","00001","00001","11110"])
_g('4', ["00010","00110","01010","10010","11111","00010","00010"])
_g('5', ["11111","10000","11110","00001","00001","10001","01110"])
_g('6', ["00110","01000","10000","11110","10001","10001","01110"])
_g('7', ["11111","00001","00010","00100","01000","01000","01000"])
_g('8', ["01110","10001","10001","01110","10001","10001","01110"])
_g('9', ["01110","10001","10001","01111","00001","00010","01100"])
_g(' ', ["00000","00000","00000","00000","00000","00000","00000"])
_g('.', ["00000","00000","00000","00000","00000","01100","01100"])
_g(',', ["00000","00000","00000","00000","01100","00100","01000"])
_g(':', ["00000","01100","01100","00000","01100","01100","00000"])
_g(';', ["00000","01100","01100","00000","01100","00100","01000"])
_g('!', ["00100","00100","00100","00100","00100","00000","00100"])
_g('?', ["01110","10001","00001","00110","00100","00000","00100"])
_g('-', ["00000","00000","00000","01110","00000","00000","00000"])
_g("'", ["00100","00100","01000","00000","00000","00000","00000"])
_g('"', ["01010","01010","01010","00000","00000","00000","00000"])
_g('(', ["00010","00100","01000","01000","01000","00100","00010"])
_g(')', ["01000","00100","00010","00010","00010","00100","01000"])
_g('/', ["00001","00010","00010","00100","01000","01000","10000"])
_g('&', ["01100","10010","10100","01000","10101","10010","01101"])
_g('$', ["00100","01111","10100","01110","00101","11110","00100"])
_g('%', ["11001","11010","00010","00100","01000","01011","10011"])
_g('#', ["01010","01010","11111","01010","11111","01010","01010"])
_g('+', ["00000","00100","00100","11111","00100","00100","00000"])
_g('=', ["00000","00000","11111","00000","11111","00000","00000"])
_g('*', ["00000","10101","01110","11111","01110","10101","00000"])
_g('_', ["00000","00000","00000","00000","00000","00000","11111"])
_g('@', ["01110","10001","10111","10101","10110","10000","01110"])
_g('[', ["01110","01000","01000","01000","01000","01000","01110"])
_g(']', ["01110","00010","00010","00010","00010","00010","01110"])
_g('^', ["00100","01010","10001","00000","00000","00000","00000"])
_g('~', ["00000","00000","01001","10110","00000","00000","00000"])
_g('\\', ["10000","01000","01000","00100","00010","00010","00001"])
_g('|', ["00100","00100","00100","00100","00100","00100","00100"])
_g('·', ["00000","00000","00000","01100","01100","00000","00000"])
_g('<', ["00010","00100","01000","10000","01000","00100","00010"])
_g('>', ["01000","00100","00010","00001","00010","00100","01000"])

def text_w(s, sc):
    return len(s) * 6 * sc - sc

def wrap(s, maxw, sc):
    words = s.split(' ')
    lines, cur = [], ''
    for wd in words:
        t = wd if not cur else cur + ' ' + wd
        if text_w(t, sc) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

# ------------------------------------------------------------------ canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i+3] = c

    def rect(self, x0, y0, x1, y1, c):
        for y in range(max(0, y0), min(self.h, y1)):
            for x in range(max(0, x0), min(self.w, x1)):
                self.set(x, y, c)

    def hline(self, x0, x1, y, c, t=1):
        for yy in range(y, y + t):
            for x in range(x0, x1):
                self.set(x, yy, c)

    def vline(self, x, y0, y1, c, t=1):
        for xx in range(x, x + t):
            for y in range(y0, y1):
                self.set(xx, y, c)

    def line(self, x0, y0, x1, y1, c, t=1):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        x, y = x0, y0
        while True:
            for a in range(t):
                for b in range(t):
                    self.set(x + a, y + b, c)
            if x == x1 and y == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x += sx
            if e2 < dx:
                err += dx
                y += sy

    def circle(self, cx, cy, r, c, fill=True):
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                d = (x - cx) ** 2 + (y - cy) ** 2
                if fill:
                    if d <= r * r:
                        self.set(x, y, c)
                else:
                    if r * r - 2 * r <= d <= r * r:
                        self.set(x, y, c)

    def poly(self, pts, c):
        ys = [p[1] for p in pts]
        for y in range(min(ys), max(ys) + 1):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                for x in range(int(xs[k]), int(xs[k + 1]) + 1):
                    self.set(x, y, c)

    def text(self, x, y, s, sc, c, bold=False):
        cx = x
        for ch in s:
            rows = _G.get(ch)
            if rows is None:
                rows = _G['?'] if ch != ' ' else _G[' ']
            for r in range(7):
                row = rows[r]
                for col in range(5):
                    if row[col] == '1':
                        for dy in range(sc):
                            for dx in range(sc):
                                self.set(cx + col * sc + dx, y + r * sc + dy, c)
                                if bold:
                                    self.set(cx + col * sc + dx + 1, y + r * sc + dy, c)
            cx += 6 * sc
        return cx

    def para(self, x, y, s, maxw, sc, c, lh=None, bold=False):
        if lh is None:
            lh = 7 * sc + 3
        lines = wrap(s, maxw, sc)
        for ln in lines:
            self.text(x, y, ln, sc, c, bold)
            y += lh
        return y, len(lines)

# -------------------------------------------------------------------- PNG
def write_png(cv, path):
    raw = bytearray()
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * cv.w * 3:(y + 1) * cv.w * 3]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(typ, data):
        c = struct.pack('>I', len(data)) + typ + data
        return c + struct.pack('>I', zlib.crc32(typ + data) & 0xffffffff)

    ihdr = struct.pack('>IIBBBBB', cv.w, cv.h, 8, 2, 0, 0, 0)
    png = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr)
    png += chunk(b'IDAT', comp)
    png += chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)

# ------------------------------------------------------------------ palette
CREAM = bytes([247, 243, 232])
NAVY = bytes([16, 28, 58])
NAVY2 = bytes([26, 42, 78])
GOLD = bytes([198, 158, 74])
RED = bytes([168, 44, 34])
INK = bytes([24, 24, 22])
GREY = bytes([96, 94, 88])
LGREY = bytes([210, 205, 190])
TEAL = bytes([28, 94, 96])
WHITE = bytes([255, 255, 255])
DARKART = bytes([30, 44, 66])
SAND = bytes([232, 214, 178])
BROWN = bytes([122, 84, 52])
ORANGE = bytes([220, 110, 40])

# ------------------------------------------------------------------ content
# 46 stories: 3 headlines + 9 secondary + 34 briefs. Every story happened
# or was first reported on Sunday 6 December 2026; sources in SELF-REVIEW.
HEADLINES = [
    ("MIDDLE EAST · CONFLICT", "GAZA CITY",
     "Israel kills Hamas military chief in Gaza strike",
     "Israel said it killed Nafez Sbeih, head of Hamas's military "
     "wing, in a dawn strike on a Gaza City flat. Medics said six "
     "people died, including two children."),
    ("SPORT · MOTOR RACING", "YAS MARINA · ABU DHABI",
     "Verstappen wins Abu Dhabi on penultimate lap",
     "Verstappen passed Piastri with two laps left to win the "
     "season finale. Champion Antonelli was third; McLaren took "
     "third in the constructors' race."),
    ("UNITED STATES · JUSTICE", "FORT HOOD · TEXAS",
     "Fort Hood gunman executed by firing squad",
     "The Army executed Nidal Hasan, who killed 13 people at Fort "
     "Hood in 2009. It was the first US military execution since "
     "1961."),
]
SECONDARY = [
    ("AFRICA · ELECTIONS", "Barrow leads Gambia count; no winner yet",
     "Barrow leads Darboe with most seats declared; no winner has "
     "been named yet."),
    ("SOUTH ASIA · SECURITY", "Eight killed in Pakistan mine attack",
     "Three foreigners were among the dead; Barrick halted mining "
     "at Reko Diq."),
    ("MIDDLE EAST · CONFLICT", "What brought down the F-16 over Hormuz?",
     "Iran now blames US friendly fire; a drone boat pulled the "
     "pilot from the sea."),
    ("EUROPE · WAR IN UKRAINE", "Russia fires 127 drones at Ukraine",
     "Five killed and 40 hurt in the south-east; Ukraine counted "
     "117 clashes in a day."),
    ("SPORT · FOOTBALL", "Sunderland stun Newcastle in derby",
     "Hume's penalty won the derby; Newcastle had Dedic sent off."),
    ("MARKETS · CRYPTO", "Bitcoin rebounds above $46,000",
     "Bitcoin bounced after a $40,833 low on Saturday; gold held "
     "near $3,795."),
    ("AUSTRALIA · REMEMBRANCE", "Bondi marks a year since mass shooting",
     "Crowds gathered at Bondi Beach on the first anniversary of "
     "the Hanukkah shooting."),
    ("UNITED KINGDOM · JUSTICE", "Two Britons freed after 18 years",
     "Cornelius and Ridley freed after 18 years in a Dubai jail."),
    ("UNITED STATES · POLITICS", "Schumer will not seek re-election in 2028",
     "The Senate Democratic leader, in office since 1974, will "
     "stand down in 2028."),
]
NUMBERS = [
    ("$46,836", "Bitcoin's price on Sunday"),
    ("127", "Russian drones fired overnight"),
    ("1.5m", "Teen accounts Meta cut in Australia"),
    ("65", "Years since last execution"),
]
TIMELINE = [
    ("03:21", "BBC: eight killed at Pakistan mine"),
    ("06:17", "Israel says Hamas chief killed in Gaza"),
    ("08:27", "Gambia count: 21 of 53 seats declared"),
    ("13:00", "Abu Dhabi GP lights out at Yas Marina"),
]
BRIEFS = [
    ("YEMEN", "Govt claims 8 strikes on Houthis in Taiz"),
    ("LEBANON", "Aoun urges calm after Hezbollah clashes"),
    ("ISRAEL", "Eisenkot races deadline to form govt"),
    ("NIGERIA", "Plateau attack toll rises to 80"),
    ("CHANNEL", "Two more migrants die in crossing"),
    ("AUSTRALIA", "Surfer dies in shark attack in NSW"),
    ("AUSTRALIA", "Meta cut 1.5m teen accounts in a year"),
    ("ECUADOR", "El Nino floods kill one, three missing"),
    ("USA", "Storms threaten 29m after tornadoes"),
    ("CYCLONE", "Bertrand spins at 165 km/h, no land hit"),
    ("INDONESIA", "Deep M5.6 quake under Java Sea"),
    ("CANADA", "Canada beat Jamaica 3-1 for W title"),
    ("WALES", "Norway rout ends Wales World Cup hopes"),
    ("F2", "Dunne first Irish Formula 2 champion"),
    ("BOXING", "Benavidez KOs Cieslak for WBC crown"),
    ("SPAIN", "Raphinha hits 100th Barca goal in 4-1 win"),
    ("UK", "Glazer: I don't blame Man Utd fans"),
    ("UK", "Police probe part of Letby investigation"),
    ("USA", "Mangione lawyers seek 25-year maximum"),
    ("GREECE", "Tax site taken offline in cyber-attack"),
    ("EURO 2028", "Draw takes place on Sunday"),
    ("FILM", "'A Girl Unknown' wins Golden Hanoman"),
    ("INDIA", "India unveils home-grown weather tech"),
    ("UK", "Burnham's Man City talks to be published"),
    ("UK", "Business secretary warns on AI laws"),
    ("UK", "McIlroy mulls break after 2027 Ryder Cup"),
    ("UK", "Tongue ruled out of South Africa tour"),
    ("USA", "USA beat Mexico 3-1 for third place"),
    ("UK", "Leeds charity makes 20,000th delivery"),
    ("USA", "FBI: AI attack tools hit governments"),
    ("UK", "Woman hurt after pipe bomb posted"),
    ("RUGBY", "Leicester beat Harlequins 32-28"),
    ("TECH", "Chrome to drop P-256 certificates"),
    ("EUROPE", "Police smash SEVA laundering ring"),
]
N_STORIES = 3 + 9 + len(BRIEFS)
assert N_STORIES == 46, N_STORIES

# ------------------------------------------------------------ dotted map
# 62 x 19 grid of land cells, rough world outline.
MAP_ROWS = [
    "......####................###########.................",
    "....########....###.......###############....######.....",
    "...##########...##......##################...#######....",
    "..###########........####################....######.....",
    "...##########........##################.....#####.......",
    "....########..........###############........###........",
    ".....######...........#############..###................",
    "......####.....###############..##..#####..##...........",
    ".......##......#################....##########..........",
    "...............###############......##########.........",
    "...............#############.........########..........",
    "................###########..........######............",
    "................#########.............####....####......",
    ".................#######..............###.....######....",
    "..................#####......................#####.....",
    "...................###.........................###......",
    "...................##..........................##.......",
    "....................#..................................",
    "........................................................",
]
# story number -> (grid col, grid row) for stories 1-9
MAP_DOTS = {
    1: (33, 6),   # Gaza City
    2: (39, 8),   # Abu Dhabi
    3: (11, 7),   # Fort Hood, Texas
    4: (26, 8),   # The Gambia
    5: (45, 4),   # Reko Diq, Pakistan
    6: (40, 5),   # Strait of Hormuz
    7: (33, 3),   # Ukraine
    8: (27, 2),   # Newcastle
    9: (8, 5),    # US West Coast / crypto markets
}

# -------------------------------------------------------------------- art
def art_gaza(cv, x, y, w, h):
    # night skyline, blast glow and smoke over Gaza City
    cv.rect(x, y, x + w, y + h, DARKART)
    cv.circle(x + w - 34, y + 22, 11, GOLD)
    cv.rect(x, y + h - 30, x + w, y + h, bytes([52, 58, 74]))
    # buildings
    for bx, bw, bh in [(8, 46, 52), (60, 34, 66), (100, 52, 44),
                       (158, 30, 60), (194, 44, 48), (244, 40, 56),
                       (290, 26, 40)]:
        cv.rect(x + bx, y + h - 30 - bh, x + bx + bw, y + h - 30,
                bytes([14, 20, 38]))
        for wy in range(3):
            for wx in range(max(1, bw // 14)):
                cv.rect(x + bx + 6 + wx * 14, y + h - 30 - bh + 8 + wy * 14,
                        x + bx + 10 + wx * 14, y + h - 26 - bh + 8 + wy * 14,
                        GOLD)
    # blast glow and smoke plume
    cv.circle(x + 170, y + 26, 22, ORANGE)
    cv.circle(x + 170, y + 26, 13, GOLD)
    cv.circle(x + 158, y + 14, 9, bytes([120, 116, 108]))
    cv.circle(x + 176, y + 8, 7, bytes([140, 136, 128]))
    cv.circle(x + 192, y + 16, 8, bytes([120, 116, 108]))

def art_f1(cv, x, y, w, h):
    # floodlit Yas Marina: track, red F1 car, chequered flag
    cv.rect(x, y, x + w, y + h, bytes([24, 20, 16]))
    cv.rect(x, y + h - 24, x + w, y + h, bytes([52, 52, 52]))
    cv.rect(x, y + h - 30, x + w, y + h - 24, WHITE)
    cv.circle(x + 52, y + 24, 13, GOLD)
    # grandstand lights
    for i in range(5):
        cv.rect(x + 30 + i * 56, y + 8, x + 34 + i * 56, y + 16, WHITE)
    # car body
    cx, cy = x + w // 2, y + h // 2 + 8
    cv.poly([(cx - 88, cy + 8), (cx - 70, cy - 2), (cx - 20, cy - 6),
             (cx + 40, cy - 6), (cx + 78, cy + 2), (cx + 88, cy + 8),
             (cx + 60, cy + 12), (cx - 60, cy + 12)], RED)
    cv.poly([(cx - 30, cy - 6), (cx - 10, cy - 16), (cx + 18, cy - 16),
             (cx + 30, cy - 6)], RED)
    cv.rect(cx - 96, cy - 14, cx - 88, cy + 10, RED)
    cv.circle(cx - 58, cy + 12, 11, bytes([20, 20, 20]))
    cv.circle(cx - 58, cy + 12, 5, GREY)
    cv.circle(cx + 58, cy + 12, 11, bytes([20, 20, 20]))
    cv.circle(cx + 58, cy + 12, 5, GREY)
    # chequered flag
    fx, fy = x + w - 46, y + 34
    for r in range(4):
        for cc in range(4):
            if (r + cc) % 2 == 0:
                cv.rect(fx + cc * 8, fy + r * 8, fx + cc * 8 + 8,
                        fy + r * 8 + 8, WHITE)
    cv.line(fx, fy, fx, fy + 44, GOLD, 2)

def art_forthood(cv, x, y, w, h):
    # flag at half-mast over a plain memorial stone, Texas dusk
    cv.rect(x, y, x + w, y + h, bytes([214, 196, 168]))
    cv.circle(x + w - 36, y + 24, 12, GOLD)
    cv.rect(x, y + h - 18, x + w, y + h, bytes([96, 84, 66]))
    # flagpole
    cv.vline(x + 70, y + 12, y + h - 18, bytes([60, 60, 60]), 3)
    cv.circle(x + 70, y + 10, 3, bytes([60, 60, 60]))
    # flag at half-mast: red/white stripes, blue canton
    cv.rect(x + 74, y + 34, x + 150, y + 62, WHITE)
    for i in range(4):
        cv.rect(x + 74, y + 34 + i * 7, x + 150, y + 37 + i * 7, RED)
    cv.rect(x + 74, y + 34, x + 102, y + 48, NAVY2)
    # memorial stone
    cv.rect(x + 180, y + h - 62, x + 292, y + h - 18, bytes([120, 116, 108]))
    cv.rect(x + 180, y + h - 62, x + 292, y + h - 56, bytes([140, 136, 128]))
    cv.text(x + 196, y + h - 50, "IN MEMORY", 2, WHITE, bold=True)
    cv.text(x + 196, y + h - 34, "OF THE 13", 2, WHITE, bold=True)
    # small stones row
    for i in range(4):
        cv.rect(x + 20 + i * 26, y + h - 34, x + 38 + i * 26, y + h - 18,
                bytes([150, 146, 138]))

def icon_box(cv, x, y, s, kind):
    cv.rect(x, y, x + s, y + s, NAVY2)
    c = GOLD
    if kind == 'ballot':
        cv.rect(x + 10, y + 16, x + s - 10, y + s - 10, c)
        cv.rect(x + s // 2 - 12, y + 10, x + s // 2 + 12, y + 16, c)
        cv.circle(x + s // 2, y + 30, 5, NAVY2)
    elif kind == 'pick':  # crossed pickaxes
        cv.line(x + 12, y + 12, x + s - 12, y + s - 12, c, 3)
        cv.line(x + s - 12, y + 12, x + 12, y + s - 12, c, 3)
        cv.line(x + 12, y + 12, x + 22, y + 10, c, 2)
        cv.line(x + s - 12, y + 12, x + s - 22, y + 10, c, 2)
    elif kind == 'jet':
        cx, cy = x + s // 2, y + s // 2
        cv.poly([(cx - 20, cy + 4), (cx - 4, cy - 2), (cx + 18, cy - 6),
                 (cx + 22, cy - 3), (cx + 4, cy + 3), (cx - 8, cy + 7)], c)
        cv.poly([(cx - 2, cy - 2), (cx + 4, cy - 10), (cx + 8, cy - 2)], c)
        cv.poly([(cx - 12, cy + 4), (cx - 6, cy + 10), (cx - 2, cy + 4)], c)
    elif kind == 'drone':
        cv.line(x + 12, y + 12, x + s - 12, y + s - 12, c, 2)
        cv.line(x + s - 12, y + 12, x + 12, y + s - 12, c, 2)
        for px, py in [(12, 12), (s - 12, 12), (12, s - 12), (s - 12, s - 12)]:
            cv.circle(x + px, y + py, 6, WHITE)
        cv.circle(x + s // 2, y + s // 2, 7, c)
    elif kind == 'ball':
        cv.circle(x + s // 2, y + s // 2, 14, WHITE)
        cv.circle(x + s // 2, y + s // 2, 14, NAVY2, fill=False)
        cv.poly([(x + s // 2 - 5, y + s // 2 - 4), (x + s // 2 + 5, y + s // 2 - 4),
                 (x + s // 2, y + s // 2 + 6)], NAVY2)
    elif kind == 'coin':
        cv.circle(x + s // 2, y + s // 2, 15, c)
        cv.text(x + s // 2 - 6, y + s // 2 - 11, "B", 3, NAVY2, bold=True)
    elif kind == 'wave':
        cv.circle(x + s - 14, y + 12, 6, c)
        for k in range(3):
            yy = y + 22 + k * 8
            cv.line(x + 10, yy, x + 20, yy, WHITE, 2)
            cv.line(x + 20, yy, x + 30, yy - 3, WHITE, 2)
            cv.line(x + 30, yy - 3, x + 40, yy, WHITE, 2)
    elif kind == 'key':
        cv.circle(x + 18, y + s // 2, 9, c)
        cv.circle(x + 18, y + s // 2, 4, NAVY2)
        cv.line(x + 26, y + s // 2, x + s - 10, y + s // 2, c, 3)
        cv.line(x + s - 16, y + s // 2, x + s - 16, y + s // 2 + 8, c, 3)
        cv.line(x + s - 10, y + s // 2, x + s - 10, y + s // 2 + 6, c, 3)
    elif kind == 'podium':
        cv.rect(x + 10, y + 14, x + s - 10, y + 20, c)
        cv.rect(x + 14, y + 20, x + 18, y + s - 10, c)
        cv.rect(x + s - 18, y + 20, x + s - 14, y + s - 10, c)
        cv.rect(x + s // 2 - 8, y + 26, x + s // 2 + 8, y + s - 10, c)

# ------------------------------------------------------------------ layout
def check_fits():
    for tag, loc, title, body in HEADLINES:
        assert len(wrap(title, 324, 3)) <= 3, title
        assert len(wrap(body, 324, 1)) <= 3, body
    for tag, title, body in SECONDARY:
        assert len(wrap(title, 258, 2)) <= 2, title
        assert len(wrap(body, 258, 1)) <= 2, body
    for tag, title in BRIEFS:
        s = tag + " - " + title
        assert len(wrap(s, 318, 1)) <= 2, s
    assert len(BRIEFS) == 34
    assert N_STORIES == 46

def draw():
    cv = Canvas(W, H, CREAM)
    # ---- masthead
    cv.rect(0, 0, W, 112, NAVY)
    cv.text(16, 14, "THE DAY IN WORLD NEWS", 2, GOLD, bold=True)
    cv.text(1024 - 16 - text_w("46 STORIES · 6 CONTINENTS · ONE PAGE", 2),
            14, "46 STORIES · 6 CONTINENTS · ONE PAGE", 2, GOLD, bold=True)
    cv.text(16, 38, "Sunday 6 December 2026", 5, WHITE, bold=True)
    cv.text(16, 88, "Every story on this page happened, or was first "
            "reported, on this day.", 2, bytes([200, 205, 220]))
    cv.rect(0, 112, W, 115, GOLD)

    # ---- headlines
    arts = [art_gaza, art_f1, art_forthood]
    colx = [16, 350, 684]
    for i, (tag, loc, title, body) in enumerate(HEADLINES):
        x = colx[i]
        arts[i](cv, x, 124, 324, 80)
        cv.text(x, 208, loc, 1, GREY, bold=True)
        cv.circle(x + 10, 228, 10, RED)
        cv.text(x + 4, 221, str(i + 1), 2, WHITE, bold=True)
        cv.text(x + 26, 222, tag, 1, RED, bold=True)
        y, _ = cv.para(x, 240, title, 324, 3, INK, lh=22, bold=True)
        cv.para(x, y + 4, body, 324, 1, INK, lh=10)
    cv.hline(16, 1008, 346, NAVY, 2)

    # ---- secondary: 3 cols x 3 rows
    icons = ['ballot', 'pick', 'jet', 'drone', 'ball', 'coin',
             'wave', 'key', 'podium']
    for i, (tag, title, body) in enumerate(SECONDARY):
        r, c = divmod(i, 3)
        x = colx[c]
        y = 356 + r * 70
        icon_box(cv, x, y, 52, icons[i])
        cv.circle(x + 69, y + 7, 7, RED)
        cv.text(x + 65, y + 1, str(i + 4), 1, WHITE, bold=True)
        cv.text(x + 80, y + 2, tag, 1, RED, bold=True)
        y2, _ = cv.para(x + 62, y + 16, title, 258, 2, INK, lh=15, bold=True)
        cv.para(x + 62, y2 + 1, body, 258, 1, INK, lh=10)
    cv.hline(16, 1008, 570, NAVY, 2)

    # ---- by the numbers
    cv.text(16, 578, "BY THE", 2, RED, bold=True)
    cv.text(16, 596, "NUMBERS", 2, RED, bold=True)
    numx = [150, 380, 610, 840]
    for (num, cap), x in zip(NUMBERS, numx):
        cv.text(x, 578, num, 4, NAVY, bold=True)
        cv.text(x, 610, cap, 1, GREY)
    cv.hline(16, 1008, 622, NAVY, 2)

    # ---- map (left) + briefs (right)
    cv.text(16, 632, "WHERE THE NEWS HAPPENED", 2, NAVY, bold=True)
    mx, my = 16, 652
    cw, ch = 5, 8
    for r, row in enumerate(MAP_ROWS):
        for cc, ch2 in enumerate(row):
            if ch2 == '#':
                cv.rect(mx + cc * cw, my + r * ch,
                        mx + cc * cw + 3, my + r * ch + 5,
                        bytes([90, 110, 100]))
    for n, (gc, gr) in MAP_DOTS.items():
        dx = mx + gc * cw + 1
        dy = my + gr * ch + 2
        cv.circle(dx, dy, 7, RED)
        cv.text(dx - 3, dy - 5, str(n), 1, WHITE, bold=True)
    cv.text(16, 810, "Numbered dots mark stories 1-9.", 1, GREY)
    cv.hline(16, 330, 828, LGREY, 1)
    cv.text(16, 838, "THE DAY IN UTC", 2, NAVY, bold=True)
    ty = 862
    for t, txt in TIMELINE:
        cv.text(16, ty, t, 2, RED, bold=True)
        cv.text(84, ty + 2, txt, 1, INK)
        ty += 22
    cv.text(16, 956, "All figures as reported by the", 1, GREY)
    cv.text(16, 968, "sources named on this page.", 1, GREY)

    # ---- briefs
    cv.text(346, 632, "ALSO ON SUNDAY 6 DECEMBER - 34 MORE STORIES",
            2, RED, bold=True)
    cv.hline(346, 1008, 652, RED, 2)
    for i, (tag, title) in enumerate(BRIEFS):
        col = i // 17
        row = i % 17
        x = 346 + col * 338
        y = 662 + row * 19
        s = "%d. %s - %s" % (13 + i, tag, title)
        lines = wrap(s, 318, 1)
        for k, ln in enumerate(lines):
            cv.text(x, y + k * 9, ln, 1, INK)
    # ---- footer
    cv.hline(16, 1008, 992, NAVY, 2)
    cv.text(16, 998,
            "All stories happened or were first reported on Sunday "
            "6 December 2026. Disputed claims are attributed.", 1, GREY)
    cv.text(16, 1010,
            "Sources: Reuters, AP, Al Jazeera, BBC, CNN, Sky Sports, "
            "The Hindu, Finnhub. Original drawings.", 1, GREY)
    return cv

def main():
    check_fits()
    cv = draw()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    write_png(cv, os.path.join(out, "entry.png"))

if __name__ == "__main__":
    main()
