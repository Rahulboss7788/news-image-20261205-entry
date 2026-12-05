#!/usr/bin/env python3
"""THE WORLD -- one-day front page for Saturday 5 December 2026.

Draws a classic broadsheet front page with PIL: masthead, dotted world
map, a hero story (U.S. F-16 down in the Strait of Hormuz), three lead
stories and 28 briefs -- 32 verified stories in all, each tagged with its
region and source outlet. Deterministic: no network, no clock, no random
numbers. Writes entry.png to $MAKEFUN_OUTPUT_DIR (default /output) and
also beside this script.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (22, 20, 18)
RULE = (22, 20, 18)
RED = (163, 22, 33)
SLATE = (31, 78, 121)
SEA = (46, 95, 122)
GRAY = (96, 90, 82)
LIGHT_GRAY = (150, 143, 132)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def text_w(draw, text, f):
    return draw.textlength(text, font=f)


def wrap(draw, text, f, width):
    """Greedy word wrap; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_centered(draw, y, text, f, fill=INK, x0=0, x1=W):
    w = text_w(draw, text, f)
    draw.text(((x0 + x1 - w) / 2, y), text, font=f, fill=fill)


def hrule(draw, y, x0=28, x1=996, width=1):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


# ---------------------------------------------------------------- map ----
def draw_map(draw, x0, y0, x1, y1):
    """Dotted world map, drawn from screen-space ellipses so the strip
    reads as a map despite its wide, short band. Hormuz is marked."""
    ellipses = [
        (210, 205, 130, 22), (95, 198, 30, 12), (330, 192, 28, 10),
        (285, 245, 30, 8), (330, 262, 42, 24),
        (520, 200, 45, 14), (495, 192, 8, 8),
        (545, 240, 55, 30),
        (640, 205, 150, 20), (665, 245, 22, 18), (730, 240, 30, 14),
        (760, 262, 35, 8), (720, 205, 60, 16), (800, 215, 10, 14),
        (830, 262, 45, 12),
    ]
    y = y0 + 4
    while y <= y1:
        x = x0 + 4
        while x <= x1:
            for cx, cy, rx, ry in ellipses:
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                    draw.ellipse([x - 2, y - 2, x + 2, y + 2], fill=SLATE)
                    break
            x += 7
        y += 7
    # Mark the hero location: the Strait of Hormuz.
    hx, hy = 659, 217
    draw.ellipse([hx - 5, hy - 5, hx + 5, hy + 5], outline=RED, width=2)
    draw.rectangle([hx + 8, hy - 8, hx + 62, hy + 6], fill=PAPER)
    draw.text((hx + 9, hy - 7), "HORMUZ", font=SANS_B(10), fill=RED)


# ------------------------------------------------------------ hero art ---
def draw_hero_art(draw, x0, y0, x1, y1):
    """Drawn scene: stricken jet diving, parachute, rescue boat."""
    draw.rectangle([x0, y0, x1, y1], fill=(188, 211, 230))
    draw.text((x0 + 6, y0 + 6), "ILLUSTRATION", font=SANS_B(9), fill=INK)
    # distant headland
    draw.polygon([(x0, y0 + 96), (x0 + 80, y0 + 76), (x0 + 170, y0 + 96)],
                 fill=(122, 128, 110))
    # sea
    sea_top = y0 + 96
    draw.rectangle([x0, sea_top, x1, y1], fill=SEA)
    for wy in (sea_top + 16, sea_top + 44, sea_top + 70):
        for wx in range(x0 + 10, x1 - 20, 48):
            draw.arc([wx, wy, wx + 34, wy + 12], 200, 340, fill=(210, 228, 238), width=2)
    # parachute and pilot (upper left)
    px, py = x0 + 70, y0 + 44
    draw.pieslice([px - 32, py - 24, px + 32, py + 24], 180, 360, fill=(214, 74, 56))
    draw.line([(px - 32, py), (px - 5, py + 40)], fill=INK, width=2)
    draw.line([(px + 32, py), (px + 5, py + 40)], fill=INK, width=2)
    draw.line([(px, py - 24), (px, py + 40)], fill=INK, width=2)
    draw.ellipse([px - 4, py + 40, px + 4, py + 48], fill=INK)
    # diving jet, nose down to the right, smoke trail behind it
    jx, jy = x0 + 200, y0 + 48
    draw.line([(jx - 96, jy - 34), (jx - 52, jy - 14)], fill=(235, 235, 235), width=6)
    draw.line([(jx - 96, jy - 34), (jx - 52, jy - 14)], fill=(176, 182, 188), width=2)
    # fuselage: long tapered body, nose at lower right
    draw.polygon([(jx - 52, jy - 16), (jx + 34, jy + 14), (jx + 44, jy + 20),
                  (jx + 30, jy + 26), (jx - 46, jy - 2)], fill=(38, 40, 44))
    # canopy
    draw.polygon([(jx - 6, jy - 4), (jx + 12, jy + 2), (jx + 8, jy + 10),
                  (jx - 8, jy + 4)], fill=(120, 30, 30))
    # swept wing
    draw.polygon([(jx - 22, jy - 6), (jx + 2, jy + 2), (jx - 14, jy + 22),
                  (jx - 30, jy + 12)], fill=(56, 58, 64))
    # tail fin
    draw.polygon([(jx - 52, jy - 16), (jx - 58, jy - 34), (jx - 40, jy - 20)],
                 fill=(56, 58, 64))
    # rescue drone boat, larger and clear of any caption
    bx, by = x0 + 96, sea_top + 40
    draw.polygon([(bx, by), (bx + 120, by), (bx + 106, by + 18), (bx + 14, by + 18)],
                 fill=(232, 232, 228))
    draw.rectangle([bx + 44, by - 18, bx + 72, by], fill=(200, 60, 40))
    draw.rectangle([bx + 50, by - 26, bx + 66, by - 18], fill=(38, 40, 44))
    draw.line([(bx + 58, by - 26), (bx + 58, by - 38)], fill=INK, width=2)
    draw.polygon([(bx + 58, by - 38), (bx + 74, by - 33), (bx + 58, by - 28)],
                 fill=(200, 60, 40))
    for wx in (bx - 26, bx + 128):
        draw.line([(wx, by + 18), (wx - 12, by + 24)], fill=(210, 228, 238), width=2)


# ------------------------------------------------------------- content ---
HERO_KICKER = "STRAIT OF HORMUZ  ·  MIDDLE EAST"
HERO_HEAD = "U.S. F-16 DOWN IN STRAIT OF HORMUZ"
HERO_DECK = ("Pilot ejects near Oman's coast and is rescued by a U.S. drone "
             "boat; Trump says he is \u201cin great shape\u201d. Iran claims "
             "friendly fire.")
HERO_BODY = ("A U.S. Air Force F-16 fighter jet crashed near the Strait of "
             "Hormuz on Friday. The pilot ejected near the coast of Oman "
             "and was picked up by an uncrewed U.S. Navy boat, officials "
             "said. President Donald Trump confirmed the pilot was "
             "\u201cin great shape\u201d. Iran said the jet was brought down "
             "by friendly fire.")

LEADS = [
    ("PAKISTAN", "Gunmen storm Reko Diq mine; 20+ hostages taken",
     "Militants stormed the copper-gold mine in Balochistan early on "
     "Saturday, taking 20+ staff hostage, among them at least two "
     "Australians. Several were killed.",
     "WION"),
    ("UKRAINE", "Russian missile hits Kyiv mall; four killed",
     "A Russian missile struck the Oasis shopping mall in Kyiv, killing "
     "at least four people and wounding 12, officials said.",
     "Xinhua"),
    ("CHINA", "Truck fire in Fujian tunnel kills 22",
     "A truck caught fire in a highway tunnel in Fujian, killing at least "
     "22 people, state media reported. The toll was later put at 26.",
     "Xinhua"),
]

# (region tag, headline, source) -- every headline <= 50 chars.
BRIEFS = [
    ("MIDDLE EAST", "U.S. destroys second Iranian sea drone in a week", "CENTCOM"),
    ("ASIA", "Unrest in Papua leaves at least 62 dead this week", "Xinhua"),
    ("U.S.", "Trump names Mike Waltz press secretary", "WION"),
    ("WORLD", "Lagarde elected chair of World Economic Forum", "Business Standard"),
    ("ECONOMY", "OECD puts global growth at 3.2% for 2026", "OECD"),
    ("MARKETS", "Stocks slide: S&P 500 -1.47%, Nikkei -2.7%", "Business Standard"),
    ("TECH", "House panel releases Huang testimony transcript", "U.S. House"),
    ("MIDDLE EAST", "Floods swamp Gaza tent camps; 2,800 shelters hit", "WION"),
    ("HEALTH", "Meningitis cases rise in Gaza's flooded camps", "WION"),
    ("RUSSIA", "Fire at Sarov nuclear centre kills five", "Xinhua"),
    ("HEALTH", "Ebola outbreak tops 12,500 cases; 6,166 dead", "Africa CDC"),
    ("U.S.", "U.S. measles cases hit 6,943, triple last year", "CDC"),
    ("EUROPE", "Britain, France deny purported call on Ukraine", "WION"),
    ("EUROPE", "Russia summons British and French envoys", "Xinhua"),
    ("ISRAEL", "Eisenkot rejects Netanyahu's unity offer", "WION"),
    ("ASIA", "Three jailed for life over Abby Choi murder", "WION"),
    ("AMERICAS", "Leaflets dropped over Havana; Cuba condemns flight", "Xinhua"),
    ("U.S.", "Top court lets Fort Hood execution proceed", "WION"),
    ("U.S.", "Ex-adviser John Bolton jailed for six months", "WION"),
    ("U.S.", "Largest wildlife crossing opens over U.S. 101", "OneTurn"),
    ("U.S.", "New York chef dies after subway beating", "OneTurn"),
    ("U.S.", "Judge lets Kennedy Center close for two years", "WION"),
    ("ECONOMY", "U.S. employers cut 6,000 jobs in November", "Business Standard"),
    ("MIDDLE EAST", "Vance meets Qatari and Emirati officials", "WION"),
    ("MIDDLE EAST", "Iran's Pezeshkian open to talks at ECO summit", "WION"),
    ("WORLD", "UN chief race: eight candidates, vetoes split", "WION"),
    ("SPORT", "Saturday's fixtures: Chelsea v Liverpool lead day", "Premier League"),
    ("MIDDLE EAST", "Iran claims F-16 was downed by friendly fire", "Xinhua"),
]


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer frame.
    d.rectangle([10, 10, W - 11, H - 11], outline=RULE, width=2)
    d.rectangle([16, 16, W - 17, H - 17], outline=RULE, width=1)

    # ---- Masthead -------------------------------------------------------
    draw_centered(d, 24, "THE WORLD", SERIF_B(72))
    hrule(d, 106, 120, 904, 2)
    draw_centered(d, 114, "SATURDAY  5  DECEMBER  2026", SANS_B(19))
    hrule(d, 142, 120, 904, 2)
    draw_centered(d, 150, "The world's news of the day \u2014 in one page",
                  SERIF(13), fill=GRAY)

    # ---- Dotted world map ------------------------------------------------
    draw_map(d, 34, 170, 990, 288)

    # ---- Hero ------------------------------------------------------------
    hy = 300
    hrule(d, hy - 8, 28, 996, 2)
    d.text((34, hy), HERO_KICKER, font=SANS_B(12), fill=RED)
    head_lines = wrap(d, HERO_HEAD, SERIF_B(40), 640)
    y = hy + 22
    for line in head_lines:
        d.text((34, y), line, font=SERIF_B(40), fill=INK)
        y += 46
    deck_lines = wrap(d, HERO_DECK, SERIF(15), 640)
    for line in deck_lines:
        d.text((34, y), line, font=SERIF(15), fill=INK)
        y += 20
    y += 4
    for line in wrap(d, HERO_BODY, SANS(12), 640):
        d.text((34, y), line, font=SANS(12), fill=INK)
        y += 16
    draw_hero_art(d, 700, hy + 22, 990, 506)

    # ---- Leads ------------------------------------------------------------
    ly = 542
    hrule(d, ly - 8, 28, 996, 1)
    col_w, gap = 300, 20
    for i, (tag, head, body, src) in enumerate(LEADS):
        x = 34 + i * (col_w + gap)
        d.text((x, ly), tag, font=SANS_B(11), fill=RED)
        yy = ly + 18
        for line in wrap(d, head, SERIF_B(18), col_w):
            d.text((x, yy), line, font=SERIF_B(18), fill=INK)
            yy += 22
        yy += 2
        for line in wrap(d, body, SANS(11), col_w):
            d.text((x, yy), line, font=SANS(11), fill=INK)
            yy += 14
        d.text((x, yy + 3), "Source: " + src, font=SANS(10), fill=GRAY)

    # ---- The day in brief --------------------------------------------------
    by = 676
    hrule(d, by - 8, 28, 996, 1)
    draw_centered(d, by, "\u2014  THE DAY IN BRIEF  \u2014", SANS_B(12))
    gy = by + 22
    bw, bh = 226, 40
    for idx, (tag, head, src) in enumerate(BRIEFS):
        col, row = idx % 4, idx // 4
        x = 34 + col * 240
        y = gy + row * bh
        d.text((x, y), tag + "  \u00b7  " + src, font=SANS_B(9), fill=RED)
        for j, line in enumerate(wrap(d, head, SANS_B(12), bw)[:2]):
            d.text((x, y + 13 + j * 14), line, font=SANS_B(12), fill=INK)

    # ---- Footer -------------------------------------------------------------
    fy = 992
    hrule(d, fy, 28, 996, 1)
    draw_centered(d, fy + 7,
                  "Sources: Xinhua  \u00b7  WION  \u00b7  Business Standard  "
                  "\u00b7  OneTurn  \u00b7  Inshorts  \u00b7  OECD  \u00b7  Africa CDC  "
                  "\u00b7  CDC  \u00b7  U.S. CENTCOM",
                  SANS(10), fill=GRAY)
    return img


def main():
    img = build()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"), "PNG")
    here = os.path.dirname(os.path.abspath(__file__))
    img.save(os.path.join(here, "entry.png"), "PNG")


if __name__ == "__main__":
    main()
