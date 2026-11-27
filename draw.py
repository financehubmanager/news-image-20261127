#!/usr/bin/env python3
"""Draw the entry image for make.fun news-image-20261127.

Renders a 1024x1024 newspaper-style infographic summing up the world news
of Friday 27 November 2026. All artwork is drawn from scratch with PIL
primitives (no photos, no copied art). Run: python3 draw.py -> entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

NAVY = (15, 42, 67)
GOLD = (233, 163, 25)
GOLD_LIGHT = (255, 214, 90)  # brighter gold: footer line 2 legibility
PAPER = (247, 243, 234)
INK = (26, 26, 26)
GREY = (70, 74, 80)
ROW_ALT = (238, 241, 244)
WHITE = (255, 255, 255)
TEAL = (14, 124, 107)
SLATE = (61, 90, 128)
CRIMSON = (164, 19, 60)
AMBER = (180, 83, 9)
GREEN = (45, 106, 79)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def bold(size):
    return ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", size)


def regular(size):
    return ImageFont.truetype(f"{FONT_DIR}/DejaVuSans.ttf", size)


def fit_size(draw, text, font_path, start, max_w):
    """Largest font size <= start whose text fits max_w."""
    size = start
    while size > 10:
        f = ImageFont.truetype(font_path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return ImageFont.truetype(font_path, 10)


def wrap(draw, text, font, max_w):
    """Greedy word wrap into lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def chip(draw, box, color):
    draw.rounded_rectangle(box, radius=18, fill=color)


def icon_ballot(draw, x, y, s):
    """Ballot box with a ballot paper and check mark (white on chip)."""
    # box
    draw.rectangle([x + s * 0.18, y + s * 0.45, x + s * 0.82, y + s * 0.88],
                   outline=WHITE, width=max(3, s // 28))
    # slot
    draw.line([x + s * 0.32, y + s * 0.45, x + s * 0.68, y + s * 0.45],
              fill=WHITE, width=max(3, s // 28))
    # ballot paper rising out of the slot
    draw.polygon([(x + s * 0.38, y + s * 0.48), (x + s * 0.62, y + s * 0.48),
                  (x + s * 0.58, y + s * 0.12), (x + s * 0.34, y + s * 0.12)],
                 outline=WHITE, width=max(3, s // 28))
    # check mark on the paper
    draw.line([(x + s * 0.40, y + s * 0.30), (x + s * 0.46, y + s * 0.38),
               (x + s * 0.58, y + s * 0.20)], fill=GOLD,
              width=max(4, s // 22), joint="curve")


def icon_storm(draw, x, y, s):
    """Cloud with lightning bolt and rain."""
    # cloud: three circles + base
    draw.ellipse([x + s * 0.12, y + s * 0.18, x + s * 0.45, y + s * 0.51], fill=WHITE)
    draw.ellipse([x + s * 0.34, y + s * 0.08, x + s * 0.68, y + s * 0.42], fill=WHITE)
    draw.ellipse([x + s * 0.58, y + s * 0.20, x + s * 0.88, y + s * 0.50], fill=WHITE)
    draw.rectangle([x + s * 0.12, y + s * 0.38, x + s * 0.88, y + s * 0.52], fill=WHITE)
    # lightning bolt
    draw.polygon([(x + s * 0.52, y + s * 0.52), (x + s * 0.38, y + s * 0.78),
                  (x + s * 0.48, y + s * 0.78), (x + s * 0.40, y + s * 0.94),
                  (x + s * 0.60, y + s * 0.66), (x + s * 0.50, y + s * 0.66)],
                 fill=GOLD)
    # rain
    for rx in (0.16, 0.78):
        draw.line([x + s * rx, y + s * 0.62, x + s * (rx - 0.05), y + s * 0.80],
                  fill=WHITE, width=max(3, s // 30))


def icon_candle(draw, x, y, s):
    """Remembrance candle with flame."""
    # flame
    draw.ellipse([x + s * 0.42, y + s * 0.08, x + s * 0.58, y + s * 0.32], fill=GOLD)
    draw.ellipse([x + s * 0.46, y + s * 0.18, x + s * 0.54, y + s * 0.30], fill=(255, 220, 120))
    # wick
    draw.line([x + s * 0.50, y + s * 0.32, x + s * 0.50, y + s * 0.38],
              fill=WHITE, width=max(3, s // 30))
    # candle body
    draw.rectangle([x + s * 0.36, y + s * 0.38, x + s * 0.64, y + s * 0.88],
                   fill=WHITE)
    # base
    draw.rectangle([x + s * 0.28, y + s * 0.88, x + s * 0.72, y + s * 0.94],
                   fill=WHITE)


def icon_drone(draw, x, y, s):
    """Quadcopter drone seen from above."""
    cx, cy = x + s * 0.5, y + s * 0.5
    # arms
    w = max(4, s // 22)
    draw.line([x + s * 0.20, y + s * 0.20, x + s * 0.80, y + s * 0.80],
              fill=WHITE, width=w)
    draw.line([x + s * 0.80, y + s * 0.20, x + s * 0.20, y + s * 0.80],
              fill=WHITE, width=w)
    # rotors
    r = s * 0.13
    for rx, ry in ((0.20, 0.20), (0.80, 0.20), (0.20, 0.80), (0.80, 0.80)):
        px, py = x + s * rx, y + s * ry
        draw.ellipse([px - r, py - r, px + r, py + r], outline=WHITE, width=w)
    # body
    draw.rectangle([cx - s * 0.13, cy - s * 0.10, cx + s * 0.13, cy + s * 0.10],
                   fill=WHITE)
    draw.ellipse([cx - s * 0.05, cy - s * 0.05, cx + s * 0.05, cy + s * 0.05],
                 fill=GOLD)


def icon_chart_down(draw, x, y, s):
    """Descending chart: bars falling left to right with an arrow."""
    # axes
    w = max(3, s // 28)
    draw.line([x + s * 0.14, y + s * 0.14, x + s * 0.14, y + s * 0.86],
              fill=WHITE, width=w)
    draw.line([x + s * 0.14, y + s * 0.86, x + s * 0.88, y + s * 0.86],
              fill=WHITE, width=w)
    # descending bars
    bars = [(0.26, 0.30), (0.44, 0.46), (0.62, 0.62)]
    bw = s * 0.11
    for bx, top in bars:
        draw.rectangle([x + s * bx, y + s * top,
                        x + s * bx + bw, y + s * 0.86], fill=WHITE)
    # arrow line over the bars
    draw.line([(x + s * 0.20, y + s * 0.22), (x + s * 0.80, y + s * 0.72)],
              fill=GOLD, width=max(4, s // 20))
    # arrowhead
    draw.polygon([(x + s * 0.80, y + s * 0.72), (x + s * 0.66, y + s * 0.66),
                  (x + s * 0.74, y + s * 0.84)], fill=GOLD)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- header ----------
    d.rectangle([0, 0, W, 168], fill=NAVY)
    date_font = fit_size(d, "FRIDAY, 27 NOVEMBER 2026",
                         f"{FONT_DIR}/DejaVuSans-Bold.ttf", 62, W - 48)
    d.text((W / 2, 30), "FRIDAY, 27 NOVEMBER 2026", font=date_font,
           fill=WHITE, anchor="ma")
    d.line([W / 2 - 180, 108, W / 2 + 180, 108], fill=GOLD, width=4)
    sub_font = regular(26)
    d.text((W / 2, 122), "T H E   W O R L D   T O D A Y", font=sub_font,
           fill=GOLD, anchor="ma")

    # ---------- lead story: New Zealand ----------
    d.rounded_rectangle([24, 180, W - 24, 388], radius=10, fill=WHITE,
                        outline=NAVY, width=3)
    chip(d, [48, 212, 160, 324], TEAL)
    icon_ballot(d, 48, 212, 112)
    d.text((200, 202), "NEW ZEALAND  •  ELECTION", font=bold(24), fill=TEAL)
    d.text((200, 232), "NEW ZEALAND DEADLOCKED", font=bold(44), fill=NAVY)
    lead = ("Final count leaves parliament 65–65. Newcomer "
            "Opportunity Party holds the keys to government.")
    ly = 292
    for line in wrap(d, lead, regular(28), W - 200 - 48):
        d.text((200, ly), line, font=regular(28), fill=GREY)
        ly += 34

    # ---------- four story rows ----------
    rows = [
        ("UNITED STATES  •  WEATHER", "STORM BATTERS THANKSGIVING",
         "900,000 lose power on the East Coast; Macy's parade moved to "
         "Saturday — a first in 100 years.", SLATE, icon_storm),
        ("GAZA  •  CONFLICT", "NINE KILLED IN GAZA STRIKES",
         "Deputy education minister among the dead, despite a year-old "
         "ceasefire.", CRIMSON, icon_candle),
        ("KUWAIT  •  GULF", "KUWAIT INTERCEPTS IRAN DRONES",
         "Four hurt by falling debris; two later died. Flights across "
         "the Gulf corridor diverted.", AMBER, icon_drone),
        ("UNITED KINGDOM  •  MIGRATION", "UK MIGRATION AT 30-YEAR LOW",
         "Net migration falls to 77,000 — down from a peak of 944,000 "
         "in 2023.", GREEN, icon_chart_down),
    ]
    y = 400
    row_h = 130
    for i, (kicker, title, summary, color, icon) in enumerate(rows):
        if i % 2 == 1:
            d.rectangle([0, y, W, y + row_h], fill=ROW_ALT)
        chip(d, [36, y + 15, 124, y + 103], color)
        icon(d, 36, y + 15, 88)
        d.text((140, y + 8), kicker, font=bold(22), fill=color)
        d.text((140, y + 34), title, font=bold(34), fill=NAVY)
        sy = y + 74
        for line in wrap(d, summary, regular(25), W - 140 - 24)[:2]:
            d.text((140, sy), line, font=regular(25), fill=GREY)
            sy += 28
        if i < len(rows) - 1:
            d.line([0, y + row_h, W, y + row_h], fill=(200, 204, 208), width=2)
        y += row_h

    # ---------- footer strip ----------
    d.rectangle([0, 920, W, H], fill=NAVY)
    d.text((W / 2, 932),
           "ALSO TODAY:  Black Friday  •  Iraq jails 8 French IS members for life",
           font=regular(26), fill=WHITE, anchor="ma")
    d.text((W / 2, 968),
           "Ukraine says N. Korea halted missile aid to Russia",
           font=regular(26), fill=GOLD_LIGHT, anchor="ma")

    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
