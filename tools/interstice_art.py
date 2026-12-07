"""Lacquered altar and offering chest textures."""
from random import Random
from PIL import Image, ImageDraw

GOLD=("#654740","#97704d","#c89761","#f0c988","#fff1bb")


def flower(d,x,y,p):
    for dx,dy in ((0,-2),(-2,-1),(2,-1),(-1,1),(1,1)):
        d.rectangle((x+dx,y+dy,x+dx+1,y+dy+1),fill=p[-2])
    d.point((x,y),fill=p[-1])


# From ink shadow to rubbed highlight. Grain stays close in value so the
# carved border and the emblem still read at normal play distance.
LACQUERS = (
    ("#392525", "#51302c", "#6b4033", "#754738", "#85513b", "#a66d48"),
    ("#202e37", "#293e47", "#355459", "#3b6063", "#486f71", "#658b83"),
    ("#3b2631", "#572d37", "#763842", "#844047", "#974d4b", "#b66d59"),
    ("#282734", "#38323f", "#494354", "#534b5a", "#62596b", "#83778a"),
)
METALS = (
    ("#76503c", "#a66f44", "#d0a165", "#eed19a"),
    ("#4f635f", "#849083", "#b8b99c", "#e3d9b1"),
    ("#77423d", "#ab6d50", "#d19a68", "#ebc593"),
    ("#535364", "#807e89", "#b3abb0", "#dbd4c7"),
)


def lacquer_surface(index):
    p = LACQUERS[index]
    image = Image.new("RGB", (32, 32), p[3])
    d = ImageDraw.Draw(image)
    rng = Random(882 + index)
    for y in range(32):
        for _ in range(3):
            x = rng.randrange(-6, 32)
            d.line((x, y, x + rng.randrange(3, 10), y), fill=rng.choice(p[2:5]))
    return image


def tray_inlay(index):
    p, m = LACQUERS[index], METALS[index]
    image = lacquer_surface(index).crop((8, 8, 24, 24))
    d = ImageDraw.Draw(image)
    d.rectangle((0, 0, 15, 15), outline=p[0])
    for x, dx in ((1, 1), (14, -1)):
        for y, dy in ((1, 1), (14, -1)):
            d.line((x, y, x + 2 * dx, y), fill=m[1])
            d.point((x, y + dy), fill=m[2])
    if index == 0:
        # A single wick catches fire above a stemmed bronze lamp.
        d.polygon([(6, 9), (5, 7), (6, 5), (8, 4), (9, 1), (10, 4),
                   (9, 6), (10, 5), (10, 7), (8, 9)], fill="#cd693c")
        d.line([(7, 8), (7, 6), (9, 4)], fill="#f3ac54")
        d.line((8, 6, 8, 8), fill="#fff0a5")
        d.line((3, 9, 12, 9), fill=m[3])
        d.line((4, 10, 11, 10), fill=m[1])
        d.line((6, 11, 9, 11), fill=m[2])
        d.line((7, 12, 8, 12), fill=m[1])
        d.line((5, 13, 10, 13), fill=m[2])
    elif index == 1:
        # A crescent's open side frames a small lacquer ferry on two ripples.
        d.ellipse((3, 2, 9, 8), fill="#ebddae")
        d.ellipse((5, 1, 10, 6), fill=p[3])
        d.line((6, 8, 7, 8), fill="#c2c2a2")
        d.line([(4, 9), (6, 11), (10, 11), (13, 8)], fill="#e0ae78")
        d.line((6, 10, 11, 10), fill="#a97955")
        d.line([(2, 12), (4, 12), (5, 13), (7, 13)], fill="#73b9af")
        d.line((9, 12, 13, 12), fill="#92c9bf")
    elif index == 2:
        # The keyed stone arch and lantern posts leave a dark opening.
        d.line([(2, 9), (4, 8), (6, 6), (9, 6), (11, 8), (13, 9)], fill=m[3])
        d.line([(2, 10), (4, 9), (6, 7), (9, 7), (11, 9), (13, 10)], fill="#da7863")
        for x, y in ((3, 7), (7, 5), (12, 7)):
            d.line((x, y - 2, x, y), fill="#d85c4d")
            d.point((x, y - 2), fill=m[2])
        for x in (3, 11):
            d.rectangle((x, 10, x + 1, 12), fill=m[1])
        d.line([(5, 12), (6, 11), (8, 11), (8, 12), (9, 12)], fill="#b08a8c")
        d.point((7, 13), fill="#d8aca1")
    else:
        # Old silver mirror with a wrapped handle and a diagonal feather.
        d.ellipse((3, 2, 12, 11), fill=m[1], outline=p[0])
        d.ellipse((4, 3, 11, 10), fill="#60586e", outline=m[2])
        d.line([(5, 6), (5, 5), (7, 3)], fill=m[3])
        d.polygon([(6, 9), (6, 7), (9, 5), (10, 5), (9, 8), (8, 8)], fill="#b6c4c4")
        d.point((8, 6), fill="#e7dce3")
        d.line((7, 11, 7, 13), fill=m[2])
        d.line((8, 11, 8, 13), fill=m[0])
    return image


def altar_skin(family, face):
    if face == "tray":
        return tray_inlay(family)
    p, m = LACQUERS[family], METALS[family]
    image = lacquer_surface(family)
    d = ImageDraw.Draw(image)
    if face == "top":
        # Only z=2..29 is exposed. Leave the grain open around the platform.
        d.rectangle((0, 2, 31, 29), outline=p[1])
        d.rectangle((2, 4, 29, 27), outline=p[5])
        d.rectangle((3, 5, 28, 26), outline=p[2])
        for x, dx in ((1, 1), (30, -1)):
            for y, dy in ((3, 1), (28, -1)):
                # Stepped metal corner with a rivet and a folded tip.
                def corner(points):
                    return [(x + dx * a, y + dy * b) for a, b in points]
                d.polygon(corner([(0, 0), (6, 0), (4, 2), (2, 2), (2, 4), (0, 6)]), fill=m[1])
                d.line(corner([(0, 5), (0, 0), (5, 0)]), fill=m[2])
                d.point(corner([(1, 1)]), fill=m[3])
                d.line(corner([(4, 4), (5, 4), (5, 3)]), fill=m[0])
        # A shadow line and two hinges ground the raised inset.
        d.rectangle((7, 7, 24, 24), outline=p[1])
        for y in (6, 25):
            d.line((14, y, 17, y), fill=m[1])
    else:
        # Whole-block UVs put tray edge, rim, apron, legs and sill in separate rows.
        for y, color in ((10, m[1]), (11, p[1]), (12, p[5]), (13, p[3]),
                         (14, p[2]), (15, p[0]), (16, p[4]), (17, p[1]),
                         (24, p[1]), (25, m[0]), (26, p[4]), (27, p[1])):
            d.line((0, y, 31, y), fill=color)
        for x in (1, 3, 28, 30):
            d.line((x, 12, x, 14), fill=m[2])
        for x in (0, 2, 29, 31):
            d.point((x, 12), fill=m[3])
            d.point((x, 14), fill=m[1])
        # Flush metalwork on the apron: lozenge, tide, double span, barbs.
        for x in (7, 15, 23):
            marks = (
                [(0, 14), (1, 13), (2, 14)],
                [(-1, 14), (0, 14), (1, 13), (3, 13)],
                [(-1, 14), (0, 13), (1, 14), (2, 13), (3, 14)],
                [(-1, 13), (1, 14), (3, 13)],
            )[family]
            d.line([(x + a, y) for a, y in marks], fill=m[1])
        # Both x-facing and z-facing legs sample these two overlapping ranges.
        for x in (6, 23):
            d.line((x, 18, x, 23), fill=p[5])
            d.line((x + 1, 19, x + 1, 22), fill=p[2])
            d.point((x, 19), fill=m[2])
        for x in (3, 9, 22, 28):
            d.line((x, 26, x + 1, 26), fill=m[1])
    return image


def altar_stone():
    p = ("#34363e", "#43454d", "#4e5056", "#57585b", "#646668", "#747575")
    image = Image.new("RGB", (32, 32), p[2])
    d = ImageDraw.Draw(image)
    rng = Random(816)
    for y in range(1, 30):
        for _ in range(3):
            x = rng.randrange(-4, 32)
            d.line((x, y, x + rng.randrange(2, 7), y), fill=rng.choice(p[1:4]))
    d.rectangle((2, 4, 29, 27), outline=p[4])
    d.rectangle((3, 5, 28, 26), outline=p[1])
    d.line((0, 28, 31, 28), fill=p[4])
    d.line((0, 31, 31, 31), fill=p[0])
    for x in (3, 12, 25):
        d.line((x, 29, x + 1, 30), fill=p[1])
        d.point((x - 1, 29), fill=p[3])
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
    parts[-1]["faces"]["up"] = {"uv": [0, 0, 16, 16], "texture": "#tray"}
    return {"parent": "minecraft:block/block",
            "textures": {"particle": "#side", "stone": "sakura_bloom:block/invocation_altar_stone"},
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
