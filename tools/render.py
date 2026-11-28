#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news front page as a 1024x1024 PNG.

Deterministic: no randomness, no timestamps, no network. Run from the
repository root:  python3 tools/render.py
Writes entry.png next to this script's repository root.
"""

import os
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 44
INK = (26, 22, 18)
RED = (178, 34, 28)
PAPER = (247, 242, 228)
RULE = (120, 110, 92)
BLUE = (31, 68, 120)
TEAL = (18, 110, 96)
ORANGE = (214, 96, 20)
GOLD = (176, 128, 20)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = font("DejaVuSerif-Bold.ttf", 58)
SERIF = font("DejaVuSerif.ttf", 26)
SANS_B = font("DejaVuSans-Bold.ttf", 23)
SANS = font("DejaVuSans.ttf", 17)
SANS_S = font("DejaVuSans.ttf", 15)
KICKER = font("DejaVuSans-Bold.ttf", 14)
DATE_F = font("DejaVuSans-Bold.ttf", 30)

# (kicker, headline, deck, pictogram key)
STORIES = [
    ("AFGHANISTAN",
     "Blast beside a school kills 7 pupils",
     "An explosives depot blew up next to a middle school in Asadabad, "
     "Kunar. About 100 people were hurt.",
     "blast"),
    ("UKRAINE WAR",
     "Record drone night, and a truce offer",
     "Russia says it shot down 1,246 Ukrainian drones overnight. Kyiv "
     "proposed a Black Sea ceasefire for food exports.",
     "drones"),
    ("SAUDI ARABIA",
     "Missile aimed at Riyadh intercepted",
     "Saudi defences stopped a Houthi cruise missile over the capital, "
     "the third weapon type fired at the kingdom in 72 hours.",
     "missile"),
    ("GAZA",
     "Strike kills two aid workers",
     "An Israeli strike killed two M\u00e9decins Sans Fronti\u00e8res staff outside "
     "a clinic in Gaza City.",
     "clinic"),
    ("AUSTRALIA",
     "Victoria votes Labor out after 12 years",
     "Liberal leader Jess Wilson is set to become premier after the state "
     "election ended Labor's long run in office.",
     "ballot"),
    ("TAIWAN",
     "Votes cast as warplanes circle",
     "Voters chose local leaders and backed a nuclear-power referendum "
     "while China sent 33 warplanes and 8 warships nearby.",
     "planes"),
    ("GERMANY",
     "Record \u20ac556bn budget passed",
     "The Bundestag approved a record \u20ac556 billion budget for 2027, "
     "the largest in the country's history.",
     "coins"),
    ("KENYA",
     "Cult leader guilty over 123 deaths",
     "Doomsday preacher Paul Mackenzie was convicted of the manslaughter "
     "of 123 followers in the Shakahola case.",
     "gavel"),
]

MARKETS = ("MARKETS  \u00b7  S&P 500 +1.6%  \u00b7  Nasdaq +2.3%  \u00b7  "
           "Gold $3,668.50")


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning lines that fit inside width pixels."""
    lines = []
    for chunk in text.split("\n"):
        words = chunk.split()
        line = ""
        for word in words:
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def pictogram(draw, key, x, y, s):
    """A small drawn symbol inside a s-by-s square at (x, y)."""
    cx, cy = x + s // 2, y + s // 2
    if key == "blast":
        draw.ellipse([x + 8, y + 8, x + s - 8, y + s - 8], fill=(250, 200, 90))
        for ang in range(0, 360, 45):
            import math
            r1, r2 = s // 4, s // 2 - 2
            a = math.radians(ang)
            draw.line([cx + r1 * math.cos(a), cy + r1 * math.sin(a),
                       cx + r2 * math.cos(a), cy + r2 * math.sin(a)],
                      fill=RED, width=4)
        draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED)
    elif key == "drones":
        draw.rectangle([x, y, x + s, y + s], fill=(38, 52, 74))
        for dx, dy in [(14, 14), (40, 26), (24, 44)]:
            draw.ellipse([x + dx - 5, y + dy - 5, x + dx + 5, y + dy + 5],
                         fill=(240, 240, 235))
            draw.line([x + dx - 11, y + dy, x + dx + 11, y + dy],
                      fill=(240, 240, 235), width=2)
    elif key == "missile":
        draw.polygon([(x + 6, y + s - 8), (x + s - 14, y + 12),
                      (x + s - 4, y + s - 14)], fill=(200, 200, 195))
        draw.line([x + 10, y + s - 12, x + s - 6, y + 16], fill=RED, width=5)
        draw.ellipse([x + s - 26, y + 4, x + s - 8, y + 22], fill=RED)
    elif key == "clinic":
        draw.rectangle([x, y, x + s, y + s], fill=(245, 245, 240))
        draw.rectangle([cx - 7, y + 12, cx + 7, y + s - 12], fill=RED)
        draw.rectangle([x + 12, cy - 7, x + s - 12, cy + 7], fill=RED)
    elif key == "ballot":
        draw.rectangle([x + 10, y + 22, x + s - 10, y + s - 6],
                       fill=(250, 250, 245), outline=INK, width=3)
        draw.rectangle([x + 18, y + 14, x + s - 18, y + 22], fill=INK)
        draw.line([x + 20, y + 40, x + 30, y + 52, x + 48, y + 28],
                  fill=TEAL, width=5)
    elif key == "planes":
        draw.rectangle([x, y, x + s, y + s], fill=(214, 232, 244))
        draw.polygon([(x + 8, y + 40), (x + s - 10, y + 18),
                      (x + s - 10, y + 44), (x + 24, y + 46)], fill=BLUE)
        draw.polygon([(x + 30, y + 46), (x + 44, y + 30), (x + 48, y + 46)],
                     fill=BLUE)
    elif key == "coins":
        for i, (dx, dy) in enumerate([(10, 26), (26, 14), (34, 34)]):
            draw.ellipse([x + dx, y + dy, x + dx + 26, y + dy + 26],
                         fill=GOLD, outline=(120, 84, 10), width=2)
        draw.text((x + 14, y + 30), "\u20ac", font=font("DejaVuSans-Bold.ttf", 20),
                  fill=(90, 60, 5))
    elif key == "gavel":
        draw.rectangle([x + 10, y + 16, x + s - 22, y + 30], fill=(120, 72, 30))
        draw.rectangle([x + 34, y + 30, x + 42, y + s - 8], fill=(120, 72, 30))
        draw.rectangle([x + 14, y + s - 12, x + s - 14, y + s - 6], fill=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer frame
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
    d.rectangle([18, 18, W - 19, H - 19], outline=RULE, width=1)

    # Masthead
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=SERIF_B)) / 2, 34), title,
           font=SERIF_B, fill=INK)
    d.line([MARGIN, 116, W - MARGIN, 116], fill=RED, width=4)
    d.line([MARGIN, 122, W - MARGIN, 122], fill=INK, width=1)

    # Dateline
    date = "SATURDAY 28 NOVEMBER 2026"
    d.text(((W - d.textlength(date, font=DATE_F)) / 2, 134), date,
           font=DATE_F, fill=RED)
    sub = "Eight stories from one day around the world"
    d.text(((W - d.textlength(sub, font=SERIF)) / 2, 172), sub,
           font=SERIF, fill=INK)
    d.line([MARGIN, 210, W - MARGIN, 210], fill=INK, width=2)

    # Story rows
    y = 224
    row_h = 90
    text_x = MARGIN + 78
    text_w = W - MARGIN - text_x
    for i, (kicker, head, deck, pic) in enumerate(STORIES):
        # Pictogram tile
        d.rectangle([MARGIN, y + 6, MARGIN + 62, y + 68],
                    outline=INK, width=2, fill=(255, 255, 250))
        pictogram(d, pic, MARGIN, y + 6, 62)
        # Kicker + headline
        d.text((text_x, y + 2), kicker, font=KICKER, fill=RED)
        d.text((text_x, y + 20), head, font=SANS_B, fill=INK)
        # Deck, wrapped to at most two lines
        lines = wrap(d, deck, SANS, text_w)[:2]
        ly = y + 48
        for line in lines:
            d.text((text_x, ly), line, font=SANS, fill=(58, 52, 44))
            ly += 20
        if i < len(STORIES) - 1:
            d.line([MARGIN, y + row_h - 6, W - MARGIN, y + row_h - 6],
                   fill=RULE, width=1)
        y += row_h

    # Markets footer strip
    d.line([MARGIN, y + 2, W - MARGIN, y + 2], fill=INK, width=2)
    d.text(((W - d.textlength(MARKETS, font=SANS_B)) / 2, y + 12), MARKETS,
           font=SANS_B, fill=INK)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                       "entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
