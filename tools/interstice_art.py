"""Lacquered altar and offering chest textures."""
from random import Random
from PIL import Image, ImageDraw

GOLD=("#654740","#97704d","#c89761","#f0c988","#fff1bb")
FAMILIES=((("#492d35","#86513e","#b97948","#d99d53","#f5c976","#fff0bf")),
          ("#253d4b","#3b586c","#4b8589","#71aaa6","#aed6cb","#e5f3dc"),
          ("#492739","#703748","#a74750","#c7675e","#ed9a78","#ffd3a1"),
          ("#302c40","#474156","#655c78","#8a839b","#b4a9bf","#e2dde0"))


def flower(d,x,y,p):
    for dx,dy in ((0,-2),(-2,-1),(2,-1),(-1,1),(1,1)):
        d.rectangle((x+dx,y+dy,x+dx+1,y+dy+1),fill=p[-2])
    d.point((x,y),fill=p[-1])


# A wick in a lamp, a breaking wave, a bridge, and a faceted bronze mirror.
# The eight-pixel inlay occupies the little raised tray in the middle.
ALTAR_INLAYS = (
    ("........", "....+...", "...+#...", "..+#+...", "...#+...", ".++++++.", "..++++..", "........"),
    ("........", "...+#+..", "..++....", ".++...+.", ".++..++.", "..++++..", ".+....+.", "........"),
    ("........", "..++++..", ".++..++.", "++....++", ".+....+.", ".+.++.+.", ".+....+.", "........"),
    ("........", "...++...", "..+##+..", ".+#..++.", ".++..++.", "..++++..", "...++...", "........"),
)


def altar_skin(family, face):
    p = FAMILIES[family]
    image = Image.new("RGB", (16, 16), p[1])
    d = ImageDraw.Draw(image)
    if face == "top":
        # Lacquer around the central inlay. Brass shoes wrap the four corners.
        for y in (2, 5, 10, 13):
            d.line((1, y, 14, y), fill=p[2])
        d.rectangle((1, 2, 14, 13), outline=p[0])
        for x, dx in ((0, 1), (15, -1)):
            for y, dy in ((1, 1), (14, -1)):
                d.line((x, y, x + 2 * dx, y), fill=GOLD[2])
                d.line((x, y, x, y + 2 * dy), fill=GOLD[2])
                d.point((x + dx, y + dy), fill=GOLD[3])
        d.rectangle((4, 4, 11, 11), fill=p[0], outline=p[2])
        for y, row in enumerate(ALTAR_INLAYS[family], 4):
            for x, pixel in enumerate(row, 4):
                if pixel != ".":
                    d.point((x, y), fill=p[5] if pixel == "#" else p[4])
    else:
        # Side UVs follow block height. Keep the top moulding bright and the
        # apron dark so the overhang is legible at inventory scale.
        for y, color in ((5, p[3]), (6, p[3]), (7, p[1]), (8, p[0]), (12, p[2]), (13, p[0])):
            d.line((0, y, 15, y), fill=color)
        for x in (0, 1, 14, 15):
            d.line((x, 6, x, 7), fill=GOLD[2])
        for x in (2, 5, 10, 13):
            d.line((x, 9, x, 11), fill=p[2])
            d.point((x, 9), fill=p[3])
        for x in (3, 7, 8, 12):
            d.point((x, 8), fill=GOLD[1])
    return image


def altar_model():
    from generate_resources import box
    parts = [
        box((1, 0, 2), (15, 2, 14), "stone"),
        box((2, 2, 3), (14, 3, 13), "side", "stone"),
    ]
    for x in (2, 11):
        for z in (3, 10):
            parts.append(box((x, 3, z), (x + 3, 7, z + 3), "side"))
    parts.extend((
        box((1, 7, 2), (15, 8, 14), "side"),
        box((0, 8, 1), (16, 10, 15), "side", "top"),
        box((4, 10, 4), (12, 11, 12), "side", "top"),
    ))
    return {"parent": "minecraft:block/block",
            "textures": {"particle": "#side", "stone": "minecraft:block/polished_deepslate"},
            "elements": parts}


def offering_wood(part):
    """Red lacquer, inset hardware and a plum crest on the offertory chest."""
    slotted = part == "slot"
    palette = (["#382d32","#453239","#533c40","#654749"] if slotted else
               ["#633c41","#764247","#854b49","#95594f","#a66958"])
    image = Image.new("RGB", (32, 32), palette[1])
    d = ImageDraw.Draw(image)
    rng = Random(2036)
    for y in range(32):
        for _ in range(rng.randint(2,5)):
            x = rng.randrange(32)
            d.line((x,y,min(31,x+rng.randint(2,8)),y),fill=rng.choice(palette[1:]))
    if slotted:
        return image
    for y in (0,14,29):
        d.line((0,y,31,y),fill=palette[0])
        d.line((0,y+1,31,y+1),fill=palette[-1])
    if part == "side":
        for x in (3,28):
            d.line((x,1,x,30),fill=palette[0],width=2)
            for y in (5,17,27):
                d.rectangle((x-1,y,x+1,y+2),fill=GOLD[0])
                d.point((x,y),fill=GOLD[3])
        # The model maps its body onto the lower part of this face.
        d.ellipse((10,15,21,26),outline=GOLD[1])
        d.ellipse((11,16,20,25),outline=GOLD[2])
        flower(d,16,21,GOLD)
    return image
