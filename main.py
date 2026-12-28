#!/usr/bin/env python3
"""Draw a single comic scene: an innocent cat beside a wrecked sofa."""

import os
from pathlib import Path

from PIL import Image, ImageDraw


W = H = 1024

# Warm room palette with a teal sofa so the orange cat pops at thumbnail size.
WALL = (248, 226, 190)
WALL_SHADE = (238, 205, 158)
FLOOR = (176, 112, 70)
FLOOR_DARK = (148, 88, 54)
RUG = (196, 74, 62)
RUG_EDGE = (238, 190, 130)
SOFA = (32, 122, 128)
SOFA_DARK = (22, 92, 102)
SOFA_LIGHT = (58, 154, 158)
SOFA_DENT = (18, 76, 88)
STUFFING = (255, 250, 238)
CAT = (244, 145, 52)
CAT_DARK = (204, 102, 34)
CAT_LIGHT = (255, 205, 140)
CREAM = (255, 242, 220)
PINK = (245, 150, 160)
INK = (62, 38, 28)
HALO = (255, 205, 64)


def rounded(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def puff(draw, cx, cy, r):
    """A cloud-like puff of sofa stuffing."""
    for dx, dy, rr in [(-r, 0, r), (0, -r // 2, r + 6), (r, 0, r), (0, r // 3, r)]:
        draw.ellipse([cx + dx - rr, cy + dy - rr, cx + dx + rr, cy + dy + rr],
                     fill=STUFFING, outline=(220, 205, 180), width=3)


def claw_marks(draw, x, y, length=90, gap=26, angle_dx=28):
    """Three parallel pale slashes."""
    for i in range(3):
        sx = x + i * gap
        draw.line([(sx, y), (sx + angle_dx, y + length)], fill=(255, 238, 205), width=11)
        draw.line([(sx, y), (sx + angle_dx, y + length)], fill=(120, 70, 40), width=3)


def fur_tuft(draw, cx, cy, scale=1.0, color=CAT):
    """A little spiky tuft of shed fur."""
    s = scale
    pts = [
        (cx - 34 * s, cy + 10 * s), (cx - 18 * s, cy - 16 * s),
        (cx - 8 * s, cy + 2 * s), (cx + 2 * s, cy - 22 * s),
        (cx + 10 * s, cy + 2 * s), (cx + 24 * s, cy - 14 * s),
        (cx + 34 * s, cy + 10 * s), (cx + 14 * s, cy + 16 * s),
        (cx - 14 * s, cy + 16 * s),
    ]
    draw.polygon(pts, fill=color, outline=CAT_DARK)


def draw_room(draw):
    draw.rectangle([0, 0, W, 700], fill=WALL)
    draw.rectangle([0, 640, W, 700], fill=WALL_SHADE)
    draw.rectangle([0, 700, W, H], fill=FLOOR)
    for y in (760, 840, 930):
        draw.line([(0, y), (W, y)], fill=FLOOR_DARK, width=6)
    # Simple window glow on the left wall, kept abstract and text-free.
    rounded(draw, [56, 70, 300, 330], 24, (255, 240, 205), outline=(190, 140, 90), width=10)
    draw.line([(178, 70), (178, 330)], fill=(190, 140, 90), width=8)
    draw.line([(56, 200), (300, 200)], fill=(190, 140, 90), width=8)
    draw.ellipse([215, 95, 275, 155], fill=(255, 205, 90))
    # Rug anchoring the foreground.
    draw.ellipse([70, 790, 980, 1010], fill=RUG, outline=RUG_EDGE, width=12)
    draw.ellipse([150, 830, 900, 975], outline=RUG_EDGE, width=6)


def draw_sofa(draw):
    # Backrest.
    rounded(draw, [250, 300, 950, 620], 70, SOFA, outline=SOFA_DARK, width=10)
    # Back cushions.
    rounded(draw, [300, 340, 560, 560], 45, SOFA_LIGHT, outline=SOFA_DARK, width=7)
    rounded(draw, [590, 340, 855, 560], 45, SOFA_LIGHT, outline=SOFA_DARK, width=7)
    # Seat cushions.
    rounded(draw, [300, 545, 575, 670], 40, (44, 138, 144), outline=SOFA_DARK, width=7)
    rounded(draw, [590, 545, 860, 670], 40, (44, 138, 144), outline=SOFA_DARK, width=7)
    # Base and legs.
    rounded(draw, [265, 640, 940, 760], 35, SOFA_DARK)
    for x in (320, 860):
        draw.rectangle([x, 750, x + 34, 810], fill=(90, 55, 35))
    # Left armrest (mostly intact).
    rounded(draw, [205, 455, 360, 745], 60, SOFA, outline=SOFA_DARK, width=10)
    rounded(draw, [230, 475, 335, 540], 35, SOFA_LIGHT)
    # Right armrest: the crime scene, shredded open.
    rounded(draw, [820, 455, 985, 745], 60, SOFA, outline=SOFA_DARK, width=10)
    rounded(draw, [845, 475, 960, 545], 35, SOFA_LIGHT)
    # Torn opening with stuffing bursting out.
    draw.polygon([(865, 545), (955, 560), (970, 660), (905, 705), (850, 640)],
                 fill=(70, 45, 35))
    puff(draw, 915, 585, 34)
    puff(draw, 885, 650, 28)
    puff(draw, 950, 655, 24)
    # Dangling fabric flaps.
    draw.polygon([(855, 560), (895, 575), (870, 650)], fill=SOFA_DARK)
    draw.polygon([(955, 575), (980, 640), (935, 630)], fill=SOFA_DARK)
    # Claw marks across armrest, back cushion, and seat.
    claw_marks(draw, 858, 470, length=70, gap=24)
    claw_marks(draw, 650, 390, length=110, gap=30)
    claw_marks(draw, 620, 575, length=70, gap=26)
    claw_marks(draw, 255, 590, length=80, gap=24)
    # Cat-shaped dent pressed into the right seat cushion.
    draw.ellipse([655, 560, 800, 655], fill=SOFA_DENT)
    draw.ellipse([700, 520, 790, 600], fill=SOFA_DENT)
    draw.polygon([(712, 535), (725, 495), (745, 530)], fill=SOFA_DENT)
    draw.polygon([(758, 530), (780, 495), (788, 538)], fill=SOFA_DENT)
    # A pale rim under the dent sells it as a pressed-in hollow.
    draw.arc([650, 555, 805, 665], start=25, end=155, fill=SOFA_LIGHT, width=9)
    # Fur left behind on the cushions.
    fur_tuft(draw, 430, 520, 0.9)
    fur_tuft(draw, 770, 430, 0.8)
    fur_tuft(draw, 500, 625, 0.7)
    # Loose stuffing drifting onto the floor.
    puff(draw, 905, 800, 26)
    puff(draw, 820, 845, 18)


def draw_toppled_cushion(draw):
    # A cushion knocked onto the floor, drawn as a tilted slab.
    # Darker underside peeking out gives the cushion real thickness.
    draw.polygon([(640, 878), (900, 823), (955, 928), (700, 993)], fill=(190, 118, 42))
    body = [(640, 855), (900, 800), (955, 905), (700, 970)]
    draw.polygon(body, fill=(238, 170, 70), outline=(180, 110, 40))
    inner = [(675, 860), (885, 818), (925, 895), (715, 945)]
    draw.polygon(inner, outline=(255, 220, 160), width=8)
    # Tufted buttons, the universal sign for "this is a cushion".
    for bx, by in ((725, 875), (800, 862), (875, 850), (760, 915), (840, 900)):
        draw.ellipse([bx - 11, by - 11, bx + 11, by + 11], fill=(190, 118, 42))
    claw_marks(draw, 760, 845, length=55, gap=22)
    fur_tuft(draw, 845, 900, 0.8)


def draw_cat(draw):
    cx = 360
    # Tail curling around the side, striped.
    draw.arc([120, 720, 430, 985], start=95, end=330, fill=CAT, width=58)
    draw.arc([120, 720, 430, 985], start=150, end=185, fill=CAT_DARK, width=60)
    draw.arc([120, 720, 430, 985], start=230, end=262, fill=CAT_DARK, width=60)
    # Sitting body: a big friendly pear shape.
    draw.ellipse([cx - 185, 560, cx + 185, 960], fill=CAT, outline=CAT_DARK, width=8)
    draw.ellipse([cx - 95, 680, cx + 95, 945], fill=CREAM)
    # Body stripes: short slashes hugging each flank.
    for y in (660, 725, 790):
        draw.line([(cx - 172, y), (cx - 118, y + 22)], fill=CAT_DARK, width=15)
        draw.line([(cx + 172, y), (cx + 118, y + 22)], fill=CAT_DARK, width=15)
    # Front legs held neatly together, paws side by side like a saint.
    rounded(draw, [cx - 78, 760, cx - 8, 945], 34, CAT, outline=CAT_DARK, width=7)
    rounded(draw, [cx + 8, 760, cx + 78, 945], 34, CAT, outline=CAT_DARK, width=7)
    draw.ellipse([cx - 92, 910, cx - 2, 970], fill=CREAM, outline=CAT_DARK, width=6)
    draw.ellipse([cx + 2, 910, cx + 92, 970], fill=CREAM, outline=CAT_DARK, width=6)
    for px in (cx - 62, cx - 32, cx + 32, cx + 62):
        draw.line([(px, 928), (px, 952)], fill=CAT_DARK, width=5)
    # Head.
    draw.ellipse([cx - 190, 300, cx + 190, 640], fill=CAT, outline=CAT_DARK, width=8)
    # Ears with pink inners.
    draw.polygon([(cx - 165, 375), (cx - 150, 215), (cx - 35, 315)], fill=CAT, outline=CAT_DARK)
    draw.polygon([(cx + 165, 375), (cx + 150, 215), (cx + 35, 315)], fill=CAT, outline=CAT_DARK)
    draw.polygon([(cx - 140, 350), (cx - 132, 255), (cx - 65, 320)], fill=PINK)
    draw.polygon([(cx + 140, 350), (cx + 132, 255), (cx + 65, 320)], fill=PINK)
    # Forehead stripes.
    for dx in (-55, 0, 55):
        draw.line([(cx + dx, 320), (cx + dx, 375)], fill=CAT_DARK, width=13)
    # Muzzle.
    draw.ellipse([cx - 105, 485, cx + 105, 615], fill=CREAM)
    # Wide innocent eyes gazing upward, away from the evidence.
    for ex in (cx - 88, cx + 88):
        draw.ellipse([ex - 46, 400, ex + 46, 510], fill=(255, 255, 255), outline=INK, width=6)
        draw.ellipse([ex - 24, 405, ex + 24, 465], fill=(70, 45, 30))
        draw.ellipse([ex - 9, 412, ex + 13, 438], fill=(255, 255, 255))
    # Raised innocent brows.
    draw.arc([cx - 140, 360, cx - 40, 420], start=200, end=335, fill=CAT_DARK, width=10)
    draw.arc([cx + 40, 360, cx + 140, 420], start=205, end=340, fill=CAT_DARK, width=10)
    # Tiny nose and small "who, me?" mouth.
    draw.polygon([(cx - 20, 520), (cx + 20, 520), (cx, 545)], fill=(225, 105, 125))
    draw.arc([cx - 42, 535, cx, 580], start=15, end=150, fill=INK, width=7)
    draw.arc([cx, 535, cx + 42, 580], start=30, end=165, fill=INK, width=7)
    # Blush cheeks.
    draw.ellipse([cx - 175, 500, cx - 105, 550], fill=(250, 175, 165))
    draw.ellipse([cx + 105, 500, cx + 175, 550], fill=(250, 175, 165))
    # Whiskers.
    for side in (-1, 1):
        for dy in (-18, 8, 34):
            draw.line([(cx + side * 95, 535 + dy // 2),
                       (cx + side * 225, 520 + dy)], fill=(255, 250, 240), width=6)
    # Halo of pure innocence floating above the ears.
    draw.ellipse([cx - 120, 150, cx + 120, 215], outline=HALO, width=22)
    draw.ellipse([cx - 120, 150, cx + 120, 215], outline=(255, 235, 160), width=7)


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (W, H), WALL)
    draw = ImageDraw.Draw(img)
    draw_room(draw)
    draw_sofa(draw)
    draw_toppled_cushion(draw)
    # Soft grounding shadow so the cat sits in the room, not on it.
    draw.ellipse([150, 920, 590, 995], fill=(160, 60, 52))
    draw_cat(draw)
    # Tiny sparkles around the halo sell the performance of innocence.
    for sx, sy in ((150, 150), (585, 135), (620, 240), (115, 265)):
        draw.polygon([(sx, sy - 26), (sx + 8, sy - 8), (sx + 26, sy),
                      (sx + 8, sy + 8), (sx, sy + 26), (sx - 8, sy + 8),
                      (sx - 26, sy), (sx - 8, sy - 8)], fill=(255, 220, 110))
    # A few stray fur tufts near the cat's paws for good measure.
    fur_tuft(draw, 560, 950, 0.8)
    fur_tuft(draw, 150, 955, 0.7)
    img.save(output_dir / "entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
