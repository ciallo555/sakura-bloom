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


def crest(d,x,y,i,p):
    if i==0: flower(d,x,y,p)
    if i==1:
        d.arc((x-4,y-4,x+3,y+2),40,210,fill=p[-2],width=2)
        d.line((x-2,y+3,x+2,y+3),fill=p[-1])
    if i==2:
        d.line([(x-4,y+1),(x-1,y-2),(x+2,y-2),(x+4,y+1)],fill=p[-1],width=2)
        d.line((x-3,y-4,x+3,y-4),fill=p[-2]);d.point((x,y+1),fill=p[-2])
    if i==3:
        d.line([(x-3,y),(x,y-3),(x+3,y),(x,y+3),(x-3,y)],fill=p[-1]);d.point((x,y),fill=p[-2])


def altar_skin(i,face):
    p=FAMILIES[i]
    im=Image.new("RGB",(32,32),p[0]);d=ImageDraw.Draw(im)
    if face=="top":
        for j,col in ((1,p[2]),(3,GOLD[1]),(6,p[1])):
            d.rectangle((j,j,31-j,31-j),outline=col)
        for x in (5,26):
            for y in (5,26):d.rectangle((x-1,y-1,x+1,y+1),fill=GOLD[2])
        d.ellipse((7,7,24,24),fill=p[1],outline=p[3])
        d.ellipse((9,9,22,22),outline=GOLD[1])
        crest(d,16,16,i,p)
    else:
        for a,b,col in ((1,3,p[2]),(4,5,p[1]),(7,24,p[1]),(26,27,p[3]),(29,30,p[1])):
            d.rectangle((0,a,31,b),fill=col)
        for x in range(-8,40,8):
            d.line([(x,16),(x+4,11),(x+8,16),(x+4,21),(x,16)],fill=p[2])
        d.ellipse((9,9,22,22),fill=p[0],outline=GOLD[1])
        crest(d,16,16,i,p)
    return im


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
