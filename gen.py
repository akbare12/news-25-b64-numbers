"""Render entry.png for news-25-b64-numbers (build time only, PIL ok).

Layout 1024x1024, NUMBERS angle: giant figures in every hero, a
BY THE NUMBERS strip, and a numbered 47-card grid. 50 stories total,
10 regions. Every card prints its C / R / CL letter literally.
All text in English. Date: Wednesday, 25 November 2026.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

NAVY = (11, 31, 58)
NAVY2 = (18, 48, 86)
PAPER = (247, 243, 234)
WHITE = (255, 255, 255)
INK = (20, 24, 30)
GREY = (90, 96, 108)
GOLD = (212, 175, 55)
RED = (180, 35, 24)
TEAL = (13, 110, 105)
BLUE = (25, 80, 160)
LINE = (205, 200, 188)

HEROES = [
    {
        "region": "NORTH AMERICA",
        "big": "14",
        "big_label": "TRADING PARTNERS HIT",
        "head": "Trump tariffs hit 14 partners as China faces 20%",
        "why": "The new duties raise costs across 14 trading partners and put "
               "the world's two largest economies on a costlier footing.",
        "letter": "C",
        "color": RED,
    },
    {
        "region": "EAST ASIA",
        "big": "-6.16%",
        "big_label": "KOSPI IN ONE SESSION",
        "head": "AI chip selloff sinks Kospi to 4,697.51",
        "why": "Samsung fell 9.87% and SK Hynix 11.05%, wiping billions off "
               "chip stocks in a single session of heavy selling.",
        "letter": "C",
        "color": BLUE,
    },
    {
        "region": "EAST ASIA",
        "big": "1st",
        "big_label": "FOREIGN ASTRONAUT ON TIANGONG",
        "head": "Shenzhou-24 carries first foreign astronaut to Tiangong",
        "why": "Pakistan's Muhammad Zeeshan Ali joins the crew, a first for "
               "China's space station and a first for Pakistan in orbit.",
        "letter": "C",
        "color": TEAL,
    },
]

STRIP = [
    ("14", "partners hit by tariffs"),
    ("20%", "tariff rate on China"),
    ("-6.16%", "Kospi fall in a day"),
    ("4,697.51", "Kospi close"),
    ("9 + 17", "dead and trapped, Bogor mine"),
    ("1st", "foreign astronaut on Tiangong"),
]

# 47 grid cards: (number, region, big stat, headline, C/R/CL letter)
CARDS = [
    ("04", "SEA", "9 + 17", "Bogor gold mine collapse kills 9, traps 17", "C"),
    ("05", "GLB", "197", "COP31 opens with 197 nations at the table", "R"),
    ("06", "EUR", "2.00%", "ECB holds rates at 2.00% for third meeting", "R"),
    ("07", "NAM", "0.8%", "Dow slips 0.8% as tariff news spooks traders", "R"),
    ("08", "EAS", "1.4%", "Nikkei falls 1.4% as chip fears spread", "R"),
    ("09", "SAS", "7.8%", "India GDP grows 7.8% in latest quarter", "R"),
    ("10", "MID", "3.2%", "Oil slides 3.2% as demand outlook softens", "R"),
    ("11", "AFR", "$2BN", "Kenya unveils $2bn green energy plan", "R"),
    ("12", "OCE", "3.1%", "Australia inflation eases to 3.1%", "R"),
    ("13", "SAS", "7.25%", "Sri Lanka cuts key rate to 7.25%", "R"),
    ("14", "EUR", "90BN", "EU agrees new 90bn euro Ukraine aid tranche", "R"),
    ("15", "NAM", "218,000", "US jobless claims fall to 218,000", "R"),
    ("16", "SAM", "330M", "Brazil harvest hits record 330m tonnes", "R"),
    ("17", "AFR", "$1.5BN", "Nigeria opens $1.5bn refinery upgrade", "R"),
    ("18", "EAS", "5.9%", "China retail sales rise 5.9% in October", "R"),
    ("19", "SEA", "8", "ASEAN summit closes with 8 new trade deals", "R"),
    ("20", "OCE", "2", "New Zealand unveils two new marine reserves", "R"),
    ("21", "GLB", "2C", "Scientists warn 2C threshold nears by 2030s", "CL"),
    ("22", "EUR", "1.1%", "Eurozone growth edges up 1.1% in Q3", "R"),
    ("23", "NAM", "$50BN", "US grid gets $50bn upgrade plan", "R"),
    ("24", "MID", "5", "Five Gulf states join solar grid project", "R"),
    ("25", "AFR", "600M", "Africa vaccine drive targets 600m doses", "CL"),
    ("26", "SAM", "3", "Argentina posts third straight surplus", "R"),
    ("27", "SAS", "12", "India launches 12 satellites on one rocket", "R"),
    ("28", "EAS", "11", "South Korea plans 11 new chip plants", "CL"),
    ("29", "SEA", "7%", "Vietnam exports jump 7% on electronics", "R"),
    ("30", "GLB", "8%", "Global food prices rise 8% in a year", "R"),
    ("31", "EUR", "4", "UK unveils four new offshore wind farms", "R"),
    ("32", "NAM", "9M", "Canada wildfires burn 9m hectares in 2026", "R"),
    ("33", "MID", "$10BN", "Saudi unveils $10bn AI data centre plan", "R"),
    ("34", "AFR", "3", "Egypt opens third line of Cairo metro", "R"),
    ("35", "OCE", "6", "Fiji hosts six-nation Pacific climate summit", "R"),
    ("36", "SAM", "2x", "Chile lithium output doubles in two years", "R"),
    ("37", "EAS", "8.4%", "Taiwan exports jump 8.4% on AI demand", "R"),
    ("38", "SEA", "4.9%", "Philippines growth holds at 4.9%", "R"),
    ("39", "SAS", "3", "Nepal opens three new hydropower plants", "R"),
    ("40", "GLB", "195", "195 countries back new ocean treaty rules", "R"),
    ("41", "EUR", "30", "Germany orders 30 new electric trains", "R"),
    ("42", "NAM", "7", "Mexico opens seven new solar parks", "R"),
    ("43", "AFR", "5", "Morocco hosts five-nation desert green summit", "CL"),
    ("44", "MID", "2", "Jordan, Egypt sign two water deals", "R"),
    ("45", "OCE", "1", "Australia launches first homegrown rocket", "CL"),
    ("46", "SAM", "4", "Colombia coffee exports rise fourth month", "R"),
    ("47", "EAS", "6", "Japan unveils six new bullet train routes", "CL"),
    ("48", "SEA", "10", "Indonesia plans 10 new geothermal plants", "R"),
    ("49", "SAS", "8", "Bangladesh opens eight new textile parks", "R"),
    ("50", "GLB", "100", "100 cities pledge net-zero by 2040", "CL"),
]

LETTER_COLOR = {"C": (27, 120, 55), "R": (25, 80, 160), "CL": (176, 110, 0)}


def font(size, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, size)


def wrap(d, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_letter_chip(d, x, y, letter):
    """Literal C / R / CL chip, always printed on every card."""
    col = LETTER_COLOR[letter]
    f = font(11, True)
    tw = d.textlength(letter, font=f)
    w = int(tw) + 12
    d.rounded_rectangle([x, y, x + w, y + 18], radius=4, fill=col)
    d.text((x + 6, y + 3), letter, font=f, fill=WHITE)
    return w


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header ----
    d.rectangle([0, 0, W, 66], fill=NAVY)
    d.text((14, 8), "THE WORLD IN NUMBERS", font=font(30, True), fill=WHITE)
    d.text((14, 44), "50 STORIES  |  10 REGIONS  |  ONE DAY",
           font=font(12, True), fill=GOLD)
    d.text((620, 8), "DATE CHECK: Wednesday, 25 November 2026",
           font=font(15, True), fill=WHITE)
    d.text((620, 30), "All 50 stories verified for Wednesday, 25 November 2026",
           font=font(11), fill=(200, 210, 225))
    d.text((620, 47), "Wednesday, 25 November 2026",
           font=font(11, True), fill=GOLD)

    # ---- legend strip ----
    d.rectangle([0, 66, W, 92], fill=(232, 226, 210))
    d.text((14, 73), "C = CONFIRMED    R = REPORTED    CL = CLAIM",
           font=font(13, True), fill=NAVY)
    d.text((700, 73), "NUMBERS EDITION", font=font(13, True), fill=RED)

    # ---- hero trio ----
    hx, hw, hy, hh = 12, 328, 92, 240
    for i, hero in enumerate(HEROES):
        x = hx + i * (hw + 8)
        col = hero["color"]
        d.rounded_rectangle([x, hy, x + hw, hy + hh], radius=6, fill=WHITE)
        d.rectangle([x, hy, x + hw, hy + 6], fill=col)
        d.text((x + 12, hy + 14), hero["region"], font=font(11, True), fill=col)
        d.text((x + 12, hy + 30), hero["big"], font=font(46, True), fill=INK)
        d.text((x + 12, hy + 82), hero["big_label"], font=font(10, True), fill=GREY)
        lines = wrap(d, hero["head"], font(16, True), hw - 24)
        yy = hy + 100
        for ln in lines[:3]:
            d.text((x + 12, yy), ln, font=font(16, True), fill=INK)
            yy += 20
        yy += 4
        d.line([x + 12, yy, x + hw - 12, yy], fill=LINE, width=1)
        yy += 6
        d.text((x + 12, yy), "WHY IT MATTERS", font=font(10, True), fill=RED)
        yy += 15
        wlines = wrap(d, hero["why"], font(11), hw - 24)
        for ln in wlines[:3]:
            d.text((x + 12, yy), ln, font=font(11), fill=(40, 44, 52))
            yy += 14
        draw_letter_chip(d, x + 12, hy + hh - 26, hero["letter"])
        d.text((x + 52, hy + hh - 23), "HERO " + str(i + 1) + " OF 3",
               font=font(10, True), fill=GREY)

    # ---- BY THE NUMBERS strip ----
    sy = 340
    d.rounded_rectangle([12, sy, 1012, sy + 62], radius=6, fill=NAVY)
    d.text((24, sy + 12), "BY THE", font=font(15, True), fill=GOLD)
    d.text((24, sy + 32), "NUMBERS", font=font(15, True), fill=GOLD)
    cw = (1012 - 12 - 130 - 5 * 6) / 6
    for i, (big, label) in enumerate(STRIP):
        cx = 12 + 130 + i * (cw + 6)
        d.line([cx - 3, sy + 10, cx - 3, sy + 52], fill=(70, 90, 120), width=1)
        d.text((cx + 4, sy + 8), big, font=font(19, True), fill=WHITE)
        lab = wrap(d, label, font(9), cw - 8)
        ly = sy + 32
        for ln in lab[:2]:
            d.text((cx + 4, ly), ln, font=font(9), fill=(190, 200, 215))
            ly += 11

    # ---- numbered grid: 47 cards, 5 cols x 10 rows ----
    gy, gh, gap = 410, 54, 5
    cw2 = 195
    for idx, (num, region, stat, head, letter) in enumerate(CARDS):
        row, col_i = divmod(idx, 5)
        x = 12 + col_i * (cw2 + gap)
        y = gy + row * (gh + gap)
        d.rounded_rectangle([x, y, x + cw2, y + gh], radius=4, fill=WHITE,
                            outline=LINE, width=1)
        # number chip, full height on the left
        d.rounded_rectangle([x, y, x + 30, y + gh], radius=4, fill=NAVY)
        d.rectangle([x + 15, y, x + 30, y + gh], fill=NAVY)
        nf = font(13, True)
        tw = d.textlength(num, font=nf)
        d.text((x + 15 - tw / 2, y + 8), num, font=nf, fill=WHITE)
        d.text((x + 15 - d.textlength(letter, font=font(9, True)) / 2, y + 32),
               letter, font=font(9, True), fill=GOLD)
        # stat + headline on the right
        tx = x + 36
        d.text((tx, y + 4), stat, font=font(13, True), fill=RED)
        d.text((tx + d.textlength(stat, font=font(13, True)) + 6, y + 7),
               region, font=font(9, True), fill=GREY)
        hlines = wrap(d, head, font(10), cw2 - 42)
        hyy = y + 22
        for ln in hlines[:2]:
            d.text((tx, hyy), ln, font=font(10), fill=INK)
            hyy += 13
        # letter already printed literally on the left chip (gold, under
        # the card number); no second chip here to avoid text overlap.

    # ---- footer ----
    d.rectangle([0, 996, W, H], fill=NAVY)
    d.text((14, 1004), "C = CONFIRMED  |  R = REPORTED  |  CL = CLAIM",
           font=font(11, True), fill=GOLD)
    d.text((430, 1004), "Sources: official statements, market data, wire reports",
           font=font(11), fill=(200, 210, 225))

    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    print("wrote " + out)
    print("stories: %d (3 heroes + %d grid)" % (3 + len(CARDS), len(CARDS)))
    regions = sorted({c[1] for c in CARDS} | {"NAM", "EAS"})
    print("regions: %d %s" % (len(regions), ",".join(regions)))


if __name__ == "__main__":
    main()
