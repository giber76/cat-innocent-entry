"""Draw entry.png: a serenely innocent cat, one blue paw, and the trail.

Single-frame gag, no words: an orange cat sits prim and blameless,
eyes serenely shut, one front paw raised in a polite wave -- except
that paw is coated in bright blue paint, a trail of blue pawprints
leads straight from a tipped-over paint can to the cat, and a drip
is falling from the raised paw. One clue (the paint), readable at
thumbnail size. Drawn at 2x with Pillow, downscaled to 1024x1024.
"""
import math
from PIL import Image, ImageDraw

S = 2  # supersample
W = H = 1024 * S
img = Image.new("RGB", (W, H), (250, 238, 214))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(x0, y0, x1, y1, **kw):
    d.ellipse(box(x0, y0, x1, y1), **kw)


def poly(pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


def line(pts, fill, width):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=int(sc(width)),
           joint="curve")


def arc(x0, y0, x1, y1, a0, a1, fill, width):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=int(sc(width)))


WALL = (250, 238, 214)
FLOOR = (64, 145, 140)
FLOOR_D = (50, 122, 118)
ORANGE = (245, 146, 42)
ORANGE_D = (214, 110, 24)
CREAM = (255, 244, 224)
PINK = (244, 140, 150)
DARK = (52, 38, 30)
BLUE = (28, 96, 235)
BLUE_D = (18, 70, 190)
GREY = (150, 158, 165)
GREY_D = (105, 114, 122)

# --- room: wall, floor, skirting -------------------------------------------
d.rectangle(box(0, 0, 1024, 1024), fill=WALL)
d.rectangle(box(0, 700, 1024, 1024), fill=FLOOR)
d.rectangle(box(0, 688, 1024, 712), fill=(255, 250, 238))
for i, y in enumerate((790, 880, 965)):
    d.rectangle(box(0, y, 1024, y + 7), fill=FLOOR_D)
# soft spotlight disc behind the cat (keeps the hero readable)
ell(430, 60, 1010, 640, fill=(255, 246, 222))

# cream rug the trail crosses (blue prints pop on it)
ell(330, 828, 1000, 992, fill=(252, 240, 216))
ell(362, 846, 968, 974, fill=(246, 226, 192))

# --- tipped paint can, bottom left ------------------------------------------
# puddle first
ell(30, 850, 360, 962, fill=BLUE)
ell(130, 824, 400, 916, fill=BLUE)
ell(220, 866, 440, 944, fill=BLUE_D)
ell(64, 866, 262, 928, fill=(70, 130, 250))
# can lying on its side, axis horizontal, open mouth facing the cat (right)
# handle arc flopped behind
arc(96, 640, 268, 780, 180, 350, GREY_D, 12)
# body
d.rectangle(box(92, 706, 252, 852), fill=GREY)
d.rectangle(box(92, 706, 252, 742), fill=(196, 204, 210))
# label: yellow band with a blue paint blob (no words)
d.rectangle(box(128, 706, 206, 852), fill=(255, 209, 64))
ell(146, 748, 188, 790, fill=BLUE)
# closed bottom end (left ellipse)
ell(62, 706, 122, 852, fill=(196, 204, 210))
ell(76, 726, 108, 832, fill=GREY)
# open mouth (right ellipse): rim + blue paint inside, spilling out
ell(222, 700, 292, 858, fill=GREY_D)
ell(234, 714, 282, 844, fill=BLUE)
ell(244, 736, 272, 800, fill=(80, 145, 255))
poly([(258, 820), (292, 820), (300, 896), (252, 896)], fill=BLUE)
# lid flat on the floor in front, blue side up
ell(96, 884, 216, 940, fill=GREY)
ell(112, 892, 200, 932, fill=BLUE)


# --- pawprints: the trail from can to cat -----------------------------------
def pawprint(cx, cy, size, angle_deg, fill=BLUE):
    """One print: big pad + four toes, rotated."""
    a = math.radians(angle_deg)
    ca, sa = math.cos(a), math.sin(a)

    def place(dx, dy, rx, ry):
        x = cx + dx * ca - dy * sa
        y = cy + dx * sa + dy * ca
        ell(x - rx, y - ry, x + rx, y + ry, fill=fill)

    place(0, size * 0.22, size * 0.52, size * 0.42)          # pad
    for dx, dy in ((-0.62, -0.34), (-0.22, -0.58), (0.22, -0.58), (0.62, -0.34)):
        place(dx * size, dy * size, size * 0.20, size * 0.26)  # toes


# alternating left/right prints marching from puddle to the cat's base
trail = [
    (392, 938, 42, 62), (472, 886, 45, 55), (544, 944, 48, 64),
    (618, 890, 50, 56),
]

# --- the cat: huge, prim, blameless -----------------------------------------
CX = 730  # cat centre x
# tail curling around the base, tip up on the right
arc(520, 640, 980, 980, 20, 200, ORANGE, 64)
arc(520, 640, 980, 980, 20, 62, ORANGE_D, 64)
# haunches / sitting body (pear)
ell(540, 430, 930, 940, fill=ORANGE)
ell(596, 560, 874, 930, fill=CREAM)  # belly
# body stripes on the flanks
for y in (540, 620, 700):
    arc(548, y, 700, y + 90, 100, 190, ORANGE_D, 16)
    arc(770, y, 922, y + 90, -10, 80, ORANGE_D, 16)
# hind feet at base
ell(548, 862, 682, 938, fill=ORANGE)
ell(788, 862, 922, 938, fill=ORANGE)
for fx in (600, 640, 840, 880):
    line([(fx, 884), (fx, 922)], ORANGE_D, 8)
# clean front leg down the middle-left of belly
ell(636, 640, 716, 920, fill=ORANGE)
ell(630, 862, 722, 936, fill=CREAM)
for fx in (662, 692):
    line([(fx, 888), (fx, 922)], ORANGE_D, 7)

# ears
poly([(566, 268), (592, 96), (700, 196)], fill=ORANGE)
poly([(904, 268), (878, 96), (770, 196)], fill=ORANGE)
poly([(592, 238), (606, 146), (664, 202)], fill=PINK)
poly([(878, 238), (864, 146), (806, 202)], fill=PINK)
# head: big round
ell(528, 150, 942, 560, fill=ORANGE)
# forehead stripes
for dx in (-70, 0, 70):
    line([(CX + dx, 168), (CX + dx, 226)], ORANGE_D, 15)
# muzzle
ell(624, 392, 846, 540, fill=CREAM)
# serene shut eyes: calm downward curves, a little too calm
arc(588, 300, 692, 380, 15, 165, DARK, 15)
arc(778, 300, 882, 380, 15, 165, DARK, 15)
# raised innocent brows
arc(596, 262, 684, 322, 200, 340, ORANGE_D, 11)
arc(786, 262, 874, 322, 200, 340, ORANGE_D, 11)
# nose + tiny smug mouth
poly([(712, 424), (758, 424), (735, 452)], fill=PINK)
arc(672, 436, 736, 492, 20, 130, DARK, 10)
arc(734, 436, 798, 492, 50, 160, DARK, 10)
# whiskers
for dy, tilt in ((-16, -14), (8, 0), (32, 14)):
    line([(640, 452 + dy), (512, 452 + dy + tilt)], (190, 170, 150), 6)
    line([(830, 452 + dy), (958, 452 + dy + tilt)], (190, 170, 150), 6)
# blush: the picture of innocence
ell(566, 402, 646, 452, fill=(250, 178, 160, 170))
ell(824, 402, 904, 452, fill=(250, 178, 160, 170))

# trail in the foreground, marching right up to the cat's feet
for x, y, s_, ang in trail:
    pawprint(x, y, s_, ang)

# --- the raised paw: polite wave, coated in blue paint ----------------------
# upper arm from shoulder up beside the head (right side)
line([(866, 630), (930, 478)], ORANGE, 88)
# paw pad facing viewer, entirely blue
ell(866, 306, 1000, 462, fill=ORANGE)
ell(892, 378, 976, 452, fill=BLUE)              # main pad
for tx in (890, 933, 976):
    ell(tx - 19, 322, tx + 19, 374, fill=BLUE)  # toe beans
# paint dripping off the paw
poly([(920, 440), (946, 440), (933, 512)], fill=BLUE)
ell(922, 500, 944, 530, fill=BLUE)
ell(948, 548, 968, 576, fill=BLUE)              # falling drop
ell(916, 612, 934, 638, fill=BLUE)              # second drop

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("wrote entry.png")
