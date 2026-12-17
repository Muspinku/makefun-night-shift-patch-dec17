"""Night Shift Operator: a retro-futuristic mission patch, drawn in code.

One 1024x1024 illustration card: a round embroidered-style mission patch for
an autonomous night-shift AI operator. Everything is vector shapes drawn with
Pillow at 2x and downscaled once, including the lettering (a small stroke
glyph set defined below), so the render is identical on every machine and
needs no font files, no network and no assets.

Output: $MAKEFUN_OUTPUT_DIR/entry.png, else /output/entry.png.
"""

import math
import os
import sys

from PIL import Image, ImageDraw

SS = 2                      # supersample factor
SIZE = 1024                 # final card side, px
W = SIZE * SS               # working canvas side
CX = CY = W // 2

# Mid-century screen-print palette: five inks, nothing else.
NAVY = (10, 29, 58)         # night ground
NAVY_DEEP = (6, 18, 38)     # card ground outside the patch
CREAM = (244, 233, 212)     # lettering / moonlight ink
AMBER = (242, 168, 29)      # lamp / visor glow
RED = (216, 67, 47)         # signal red
TEAL = (30, 122, 120)       # operator suit


def pt(x, y):
    """Scale a design-space point (1024 grid) to the working canvas."""
    return (x * SS, y * SS)


def box(x0, y0, x1, y1):
    return [x0 * SS, y0 * SS, x1 * SS, y1 * SS]


# ---------------------------------------------------------------------------
# Stroke lettering. Each glyph is polylines on a 4 wide x 6 tall grid,
# drawn with round joints so it reads like stencilled patch lettering.
# ---------------------------------------------------------------------------
GLYPHS = {
    "A": [[(0, 6), (2, 0), (4, 6)], [(0.8, 4), (3.2, 4)]],
    "C": [[(3.8, 1.2), (2.6, 0.2), (1.2, 0.4), (0.2, 1.8), (0.2, 4.2),
           (1.2, 5.6), (2.6, 5.8), (3.8, 4.8)]],
    "E": [[(3.6, 0), (0, 0), (0, 6), (3.6, 6)], [(0, 3), (3, 3)]],
    "F": [[(3.6, 0), (0, 0), (0, 6)], [(0, 3), (3, 3)]],
    "G": [[(3.8, 1.2), (2.6, 0.2), (1.2, 0.4), (0.2, 1.8), (0.2, 4.2),
           (1.2, 5.6), (2.8, 5.8), (3.9, 4.6), (3.9, 3.4), (2.4, 3.4)]],
    "H": [[(0, 0), (0, 6)], [(4, 0), (4, 6)], [(0, 3), (4, 3)]],
    "I": [[(2, 0), (2, 6)], [(0.6, 0), (3.4, 0)], [(0.6, 6), (3.4, 6)]],
    "L": [[(0, 0), (0, 6), (3.6, 6)]],
    "M": [[(0, 6), (0, 0), (2, 3.2), (4, 0), (4, 6)]],
    "N": [[(0, 6), (0, 0), (4, 6), (4, 0)]],
    "O": [[(1.2, 0.2), (2.8, 0.2), (3.9, 1.4), (3.9, 4.6), (2.8, 5.8),
           (1.2, 5.8), (0.1, 4.6), (0.1, 1.4), (1.2, 0.2)]],
    "P": [[(0, 6), (0, 0), (2.9, 0), (3.9, 1.1), (3.9, 2.4), (2.9, 3.4),
           (0, 3.4)]],
    "R": [[(0, 6), (0, 0), (2.9, 0), (3.9, 1.1), (3.9, 2.4), (2.9, 3.4),
           (0, 3.4)], [(2.2, 3.4), (4, 6)]],
    "S": [[(3.7, 1.1), (2.5, 0.1), (1.1, 0.3), (0.2, 1.5), (0.7, 2.8),
           (3.2, 3.6), (3.8, 4.8), (2.7, 5.9), (1.2, 5.8), (0.2, 4.9)]],
    "T": [[(0, 0), (4, 0)], [(2, 0), (2, 6)]],
    "V": [[(0, 0), (2, 6), (4, 0)]],
    "Y": [[(0, 0), (2, 2.8), (4, 0)], [(2, 2.8), (2, 6)]],
    "0": [[(1.2, 0.2), (2.8, 0.2), (3.9, 1.4), (3.9, 4.6), (2.8, 5.8),
           (1.2, 5.8), (0.1, 4.6), (0.1, 1.4), (1.2, 0.2)],
          [(1, 5), (3, 1)]],
    "2": [[(0.3, 1.3), (1.3, 0.2), (2.9, 0.2), (3.8, 1.4), (3.4, 2.9),
           (0.2, 6), (3.8, 6)]],
    "3": [[(0.3, 0.9), (1.6, 0), (3, 0.3), (3.8, 1.6), (3, 2.9), (1.7, 3)],
          [(3, 2.9), (3.9, 4.2), (3, 5.8), (1.4, 6), (0.3, 5.1)]],
    "4": [[(2.9, 6), (2.9, 0), (0.1, 4.3), (4, 4.3)]],
    "7": [[(0.1, 0), (3.9, 0), (1.7, 6)]],
    "/": [[(3.4, 0), (0.6, 6)]],
    ":": [],
    ".": [],
    " ": [],
}
DOTS = {":": [(2, 1.6), (2, 4.4)], ".": [(2, 5.6)]}
GLYPH_W, GLYPH_H = 4.0, 6.0


def draw_glyph(draw, ch, x, y, unit, colour, weight):
    """Draw one glyph with its top-left at (x, y); unit = px per grid step."""
    for line in GLYPHS.get(ch, []):
        pts = [(x + gx * unit, y + gy * unit) for gx, gy in line]
        draw.line(pts, fill=colour, width=int(weight), joint="curve")
        r = weight / 2
        for px, py in (pts[0], pts[-1]):
            draw.ellipse([px - r, py - r, px + r, py + r], fill=colour)
    for gx, gy in DOTS.get(ch, []):
        r = weight * 0.62
        px, py = x + gx * unit, y + gy * unit
        draw.ellipse([px - r, py - r, px + r, py + r], fill=colour)


def text_width(text, unit, tracking):
    return len(text) * (GLYPH_W * unit + tracking) - tracking


def draw_text(draw, text, cx, cy, unit, colour, weight, tracking=None):
    """Straight lettering centred on (cx, cy) in working-canvas px."""
    if tracking is None:
        tracking = unit * 1.15
    x = cx - text_width(text, unit, tracking) / 2
    y = cy - GLYPH_H * unit / 2
    for ch in text:
        draw_glyph(draw, ch, x, y, unit, colour, weight)
        x += GLYPH_W * unit + tracking


def draw_arc_text(img, text, radius, centre_deg, unit, colour, weight,
                  flip=False, tracking=None):
    """Lettering along a circular arc, each glyph rotated to the tangent.

    centre_deg is measured clockwise from 12 o'clock. With flip=True the
    letters hang inside the bottom arc, still upright to the reader.
    """
    if tracking is None:
        tracking = unit * 1.3
    step = (GLYPH_W * unit + tracking) / radius      # radians per glyph
    total = step * len(text) - tracking / radius
    start = math.radians(centre_deg) - total / 2
    tile = int((GLYPH_W + 2) * unit)
    for i, ch in enumerate(text):
        ang = start + step * i + (GLYPH_W * unit) / (2 * radius)
        if flip:
            ang = math.radians(centre_deg) + total / 2 - step * i \
                - (GLYPH_W * unit) / (2 * radius)
        layer = Image.new("RGBA", (tile, tile), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        draw_glyph(ld, ch, unit, tile / 2 - GLYPH_H * unit / 2,
                   unit, colour + (255,), weight)
        rot = -math.degrees(ang) if not flip else 180 - math.degrees(ang)
        layer = layer.rotate(rot, resample=Image.BICUBIC, expand=False)
        px = CX + radius * math.sin(ang) - tile / 2
        py = CY - radius * math.cos(ang) - tile / 2
        img.alpha_composite(layer, (int(px), int(py)))


def star(draw, x, y, r, colour):
    """Four-point sparkle star, the retro agency kind."""
    draw.polygon([pt(x, y - r), pt(x + r * 0.22, y - r * 0.22),
                  pt(x + r, y), pt(x + r * 0.22, y + r * 0.22),
                  pt(x, y + r), pt(x - r * 0.22, y + r * 0.22),
                  pt(x - r, y), pt(x - r * 0.22, y - r * 0.22)], fill=colour)


def disc(draw, x, y, r, fill, outline=None, width=1):
    draw.ellipse(box(x - r, y - r, x + r, y + r), fill=fill,
                 outline=outline, width=int(width * SS))


def ring(draw, x, y, r, colour, width):
    draw.ellipse(box(x - r, y - r, x + r, y + r), outline=colour,
                 width=int(width * SS))


def draw_patch(img):
    d = ImageDraw.Draw(img)

    # Card ground: deep night, with a sparse starfield in the corners so
    # the patch floats on the same sky it depicts.
    d.rectangle([0, 0, W, W], fill=NAVY_DEEP)
    for x, y, r in [(70, 90, 13), (950, 70, 16), (90, 940, 15), (940, 950, 12),
                    (150, 470, 10), (880, 500, 10), (500, 46, 10),
                    (60, 250, 9), (965, 300, 9), (250, 975, 9), (760, 968, 11)]:
        star(d, x, y, r, (70, 96, 140))

    # --- Patch body: stitched cream edge, signal-red band, night field ---
    disc(d, 512, 512, 486, CREAM)
    # stitch dashes just inside the cream edge
    for i in range(72):
        a = math.radians(i * 5)
        x0, y0 = 512 + 468 * math.sin(a), 512 - 468 * math.cos(a)
        x1, y1 = 512 + 452 * math.sin(a), 512 - 452 * math.cos(a)
        d.line([pt(x0, y0), pt(x1, y1)], fill=RED, width=int(7 * SS))
    disc(d, 512, 512, 442, RED)
    disc(d, 512, 512, 428, NAVY)
    ring(d, 512, 512, 428, CREAM, 5)

    # --- Sky inside the patch: crescent moon, stars, orbit swoosh ---
    disc(d, 768, 348, 76, AMBER)                    # moon
    disc(d, 732, 322, 68, NAVY)                     # its shadow bite
    for x, y, r in [(306, 300, 15), (400, 238, 11), (252, 420, 11),
                    (626, 226, 11), (812, 486, 12), (222, 560, 11),
                    (816, 620, 11), (318, 648, 10), (700, 640, 10)]:
        star(d, x, y, r, CREAM)
    # diagonal orbit ellipse (space-agency swoosh), drawn as an arc band
    orbit = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    od = ImageDraw.Draw(orbit)
    od.ellipse(box(512 - 395, 512 - 150, 512 + 395, 512 + 150),
               outline=AMBER + (255,), width=int(13 * SS))
    orbit = orbit.rotate(24, resample=Image.BICUBIC, center=(CX, CY))
    # keep the swoosh inside the patch field
    mask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(mask).ellipse(box(512 - 424, 512 - 424, 512 + 424, 512 + 424),
                                 fill=255)
    img.paste(Image.composite(orbit, Image.new("RGBA", (W, W), (0, 0, 0, 0)),
                              mask), (0, 0), Image.composite(
        orbit.split()[3], Image.new("L", (W, W), 0), mask))
    d = ImageDraw.Draw(img)
    # little satellite riding the orbit, top-left
    sx, sy = 238, 452
    d.rounded_rectangle(box(sx - 26, sy - 18, sx + 26, sy + 18),
                        radius=int(8 * SS), fill=CREAM)
    d.rectangle(box(sx - 78, sy - 12, sx - 32, sy + 12), fill=(38, 150, 146))
    d.rectangle(box(sx + 32, sy - 12, sx + 78, sy + 12), fill=(38, 150, 146))
    disc(d, sx, sy, 9, RED)

    # --- The operator: bold robot bust, front and centre ---
    # shoulders / suit
    d.polygon([pt(322, 856), pt(352, 690), pt(430, 628), pt(594, 628),
               pt(672, 690), pt(702, 856)], fill=TEAL)
    d.polygon([pt(430, 628), pt(594, 628), pt(640, 856), pt(384, 856)],
              fill=(22, 96, 94))
    # chest console: gauge, buttons, status lights
    d.rounded_rectangle(box(446, 686, 578, 788), radius=int(18 * SS),
                        fill=NAVY, outline=CREAM, width=int(6 * SS))
    ring(d, 492, 726, 26, CREAM, 6)
    d.line([pt(492, 726), pt(509, 709)], fill=AMBER, width=int(8 * SS))
    disc(d, 492, 726, 7, RED)
    for i, c in enumerate([RED, AMBER, CREAM]):
        disc(d, 542, 704 + i * 32, 11, c)
    for i in range(4):
        disc(d, 460 + i * 29, 768, 8, AMBER if i < 3 else CREAM)
    # collar ring
    d.rounded_rectangle(box(446, 606, 578, 648), radius=int(20 * SS),
                        fill=AMBER)
    # head: cream dome helmet with a dark visor
    d.rounded_rectangle(box(392, 330, 632, 618), radius=int(118 * SS),
                        fill=CREAM)
    d.rounded_rectangle(box(424, 392, 600, 556), radius=int(80 * SS),
                        fill=NAVY_DEEP)
    # visor glow: two amber eyes and a calm mouth line
    disc(d, 478, 466, 22, AMBER)
    disc(d, 546, 466, 22, AMBER)
    disc(d, 470, 458, 7, CREAM)
    disc(d, 538, 458, 7, CREAM)
    d.arc(box(478, 486, 546, 540), start=15, end=165, fill=AMBER,
          width=int(9 * SS))
    # helmet stripe + side ear-caps (headset)
    d.rectangle(box(492, 330, 532, 392), fill=RED)
    disc(d, 392, 500, 40, RED)
    disc(d, 632, 500, 40, RED)
    disc(d, 392, 500, 18, AMBER)
    disc(d, 632, 500, 18, AMBER)
    # headset boom mic reaching to the visor
    d.line([pt(632, 528), pt(640, 586), pt(584, 592)], fill=CREAM,
           width=int(11 * SS), joint="curve")
    disc(d, 576, 592, 14, RED)
    # antenna with signal beacon
    d.line([pt(512, 332), pt(512, 252)], fill=CREAM, width=int(11 * SS))
    disc(d, 512, 238, 22, RED)
    disc(d, 512, 238, 10, CREAM)
    for r in (40, 62):
        d.arc(box(512 - r, 238 - r, 512 + r, 238 + r), start=200, end=340,
              fill=AMBER, width=int(8 * SS))

    # shoulder insignia: amber star left, red chevrons right
    star(d, 392, 716, 26, AMBER)
    for i in range(2):
        yy = 700 + i * 30
        d.line([pt(604, yy + 18), pt(632, yy), pt(660, yy + 18)],
               fill=RED, width=int(11 * SS), joint="curve")

    # ground-control domes at the patch base, either side of the banner
    d.pieslice(box(150, 730, 290, 870), start=180, end=360, fill=NAVY_DEEP,
               outline=CREAM, width=int(5 * SS))
    d.pieslice(box(734, 730, 874, 870), start=180, end=360, fill=NAVY_DEEP,
               outline=CREAM, width=int(5 * SS))
    for x, y in [(196, 772), (228, 758), (772, 758), (804, 772)]:
        d.rectangle(box(x, y, x + 14, y + 18), fill=AMBER)

    # --- Lettering: arc name on top, two-line banner across the base ---
    draw_arc_text(img, "NIGHT SHIFT", radius=366 * SS, centre_deg=0,
                  unit=11.5 * SS, colour=CREAM, weight=10.5 * SS,
                  tracking=10 * SS)
    d = ImageDraw.Draw(img)
    star(d, 150, 512, 19, AMBER)
    star(d, 874, 512, 19, AMBER)
    # banner ribbon over the suit base
    d.polygon([pt(252, 798), pt(772, 798), pt(806, 864), pt(772, 930),
               pt(252, 930), pt(218, 864)], fill=RED)
    d.line([pt(252, 798), pt(772, 798), pt(806, 864), pt(772, 930),
            pt(252, 930), pt(218, 864), pt(252, 798)], fill=CREAM,
           width=int(6 * SS), joint="curve")
    draw_text(d, "OPERATOR", CX, 836 * SS, unit=11.4 * SS,
              colour=CREAM, weight=10.5 * SS, tracking=12 * SS)
    draw_text(d, "AI 03:00 24/7", CX, 898 * SS, unit=7.6 * SS,
              colour=CREAM, weight=7.5 * SS, tracking=8 * SS)


def render():
    img = Image.new("RGBA", (W, W), NAVY_DEEP + (255,))
    draw_patch(img)
    return img.convert("RGB").resize((SIZE, SIZE), Image.LANCZOS)


def output_path():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(chosen, exist_ok=True)
    return os.path.join(chosen, "entry.png")


def main():
    card = render()
    target = output_path()
    card.save(target, format="PNG", optimize=True)
    print(f"wrote {target} ({os.path.getsize(target)} bytes, "
          f"{card.width}x{card.height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
