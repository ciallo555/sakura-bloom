"""Paint the keeper's face and ceremonial silk in the local coordinates of each UV face."""
from math import cos, sin, pi
from PIL import Image, ImageColor, ImageDraw

PEARL = ("#b8aebb", "#ccc3ce", "#e1dce3", "#f3edf0")
RUBY = ("#702d46", "#a14055", "#c4515c", "#e47d79")
IVORY = ("#cdbcc5", "#e0cfd0", "#f5e9df", "#fff6e6")
GOLD = ("#966347", "#c58c51", "#e9b66b", "#ffe0a0")
SKIN = ("#d8a99f", "#e8c5ba", "#f5ded1", "#ffebdf")
PINK = ("#c47e87", "#df9a9e", "#f3bdb6", "#ffded1")
PLUM = ("#4f3045", "#733948", "#a64c59", "#d17273")
COLORS = dict(face=SKIN, jaw=SKIN, chin=SKIN, skin=SKIN, pearl=PEARL, fringe=PEARL, underside=PEARL,
              coat=IVORY, sleeve=IVORY, tabi=IVORY, bodice=IVORY, hem=IVORY,
              skirt=RUBY, crimson=RUBY, obi=PLUM, bow=PLUM,
              stole=GOLD, filigree=GOLD, sandal=GOLD, petal=PINK)

def mix(a,b,f):
    a,b=ImageColor.getrgb(a),ImageColor.getrgb(b)
    return tuple(round(x+(y-x)*f) for x,y in zip(a,b))

def plum(d,x,y,r,dark,light):
    for dx,dy in ((0,-1),(-1,-.3),(1,-.3),(-.6,.75),(.6,.75)):
        a,b=x+dx*r,y+dy*r
        d.ellipse((a-r*.52,b-r*.52,a+r*.52,b+r*.52),fill=dark)
        d.point((a,b),fill=light)
    d.point((x,y),fill=light)

def portrait(im, kind):
    # Artwork is normalized to a 64 x 56 face, including the tapered lash line and two iris glints.
    f=Image.new("RGB",(64,56),SKIN[2])
    d=ImageDraw.Draw(f)
    for y in range(56):
        for x in range(64):
            edge=(abs(x-31.5)/32)**4
            f.putpixel((x,y),mix("#ffebdf","#e9beb4",min(.72,.40*edge+.6*max(0,12-y)/12+.13*max(0,y-48)/8)))
    for mirrored in (False,True):
        eye=Image.new("RGBA",(28,29));e=ImageDraw.Draw(eye)
        e.line([(4,6),(9,4),(15,3),(21,5)],fill="#ba929b",width=1)
        e.polygon([(3,12),(8,10),(16,10),(22,13),(21,19),(18,22),(10,23),(5,20)],fill="#fff8f0")
        e.polygon([(7,12),(10,10),(18,11),(19,15),(17,20),(15,22),(10,22),(8,20)],fill="#39405d")
        e.polygon([(9,13),(16,12),(17,17),(16,20),(11,21),(9,19)],fill="#56759d")
        e.polygon([(10,17),(12,18),(16,15),(15,19),(12,21),(10,20)],fill="#79a9c6")
        e.line([(11,20),(14,20),(16,18)],fill="#bed9dd",width=1)
        e.polygon([(11,12),(15,12),(14,16),(12,17),(11,15)],fill="#33384f")
        e.rectangle((9,12,11,14),fill="#fff8e9");e.point((16,17),fill="#fffcf1")
        e.line([(5,20),(7,21),(10,22)], fill="#a87980")
        e.line([(4,21),(6,20)],fill="#785162")
        e.polygon([(1,9),(6,10),(9,8),(16,8),(20,10),(23,13),(17,11),(10,11),(5,14)],fill="#4b3446")
        e.line([(3,12),(1,11)],fill="#513649");e.point((3,14),fill="#775061")
        e.line([(12,8),(16,8),(20,10)],fill="#895360")
        if mirrored:eye=eye.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        f.paste(eye,(2 if not mirrored else 34,14),eye)
        for x,y in ((8,39),(12,38),(16,39)):
            x=63-x if mirrored else x
            d.line((x,y,x-1,y+2),fill="#e8b8b1")
    d.line([(31,39),(30,40)],fill="#e6bcb0")
    d.line([(30,45),(31,45),(32,45)],fill="#c09694")
    d.point((32,46),fill="#f5c7bb")
    region={"face":(0,0,64,45),"jaw":(2,45,62,53),"chin":(4,53,60,56)}[kind]
    return f.crop(region).resize(im.size,Image.Resampling.LANCZOS)

def tile(kind,w,h,face):
    p=COLORS[kind]
    im=Image.new("RGB",(w,h),p[2]);d=ImageDraw.Draw(im)
    vertical=face not in ("up","down")
    shade=.22 if face in ("east","west") else .38 if face=="down" else .1
    if kind in ("face","jaw","chin") and face=="north":return portrait(im,kind)
    if kind in ("pearl","fringe","underside"):
        for y in range(h):
            for x in range(w):
                u=x/max(w-1,1);v=y/max(h-1,1)
                folds=.08*cos((u*3.5+.16*v)*pi*2)+.045*cos((u*8-.2*v)*pi*2)
                band=.11*max(0,1-abs(v-.40)/.20)
                depth=.26*(1-u)**2+.09*v+.06*(kind=="underside")
                im.putpixel((x,y),mix(p[3],p[0],max(.04,min(.95,shade+depth+folds-band))))
        return im
    for x in range(w):
        u=x/max(1,w-1)
        ripple=(.12*cos(4*pi*u)+.07*cos(8*pi*u)) if kind in ("skirt","sleeve","stole","bow") and vertical else 0
        d.line((x,0,x,h-1),fill=mix(p[2],p[0],max(0,shade+ripple+abs(u-.5)*.17)))
    if not vertical: return im
    if kind=="bodice" and face=="north":
        for s in (-1,1):
            d.line([(w*.5, h*.32),(w*(.5+.34*s),0)],fill=PLUM[0],width=2)
            d.line([(w*.5,h*.49),(w*(.5+.25*s),h*.37),(w*(.5+.21*s),h*.52),(w*.5,h*.49),
                    (w*(.5+.16*s),h*.68)],fill=PLUM[1],width=2)
    elif kind=="stole":
        d.line((1,0,1,h-1),fill=GOLD[3])
        if w>6:
            d.line((w-2,0,w-2,h-1),fill=GOLD[0])
            for y in range(10,h-2,14):
                d.line([(w*.5,y-4),(w-3,y),(w*.5,y+4),(2,y),(w*.5,y-4)], fill=GOLD[0])
                d.point((w//2,y),fill=IVORY[3])
    elif kind in ("sleeve","skirt","hem") and h>=14:
        d.line((0,h-3,w,h-3),fill=GOLD[2])
        gap=6 if kind=="sleeve" else 4
        d.line((0,h-gap,w,h-gap),fill=PINK[1] if kind=="sleeve" else GOLD[0])
        if w>=12 and kind!="hem":
            # A climbing plum branch wraps around each sleeve and the hem of the hakama.
            base=h-9
            d.line([(w*.05,base-8),(w*.29,base-4),(w*.51,base-5),(w*.74,base-1),(w-1,base)],
                   fill=GOLD[1] if kind=="skirt" else PINK[0],width=1)
            for x,y in ((w*.27,base-5),(w*.57,base-7),(w*.8,base-2)):
                plum(d,x,y,2.1,IVORY[2] if kind=="skirt" else PINK[2],GOLD[2])
    elif kind=="obi":
        for y in (2,h-3,h//2):
            d.line((0,y,w-1,y),fill=GOLD[2])
        for x in range(2,w,6):d.line((x,h//2+1,x+2,h//2-2),fill=IVORY[1])
    elif kind=="sandal":
        for x in range(-h,w,4):d.line((x,h-1,x+h,0),fill=GOLD[1])
    elif kind in ("filigree","petal","bow"):
        d.line((0,0,w-1,0),fill=p[3]);d.line((0,h-1,w-1,h-1),fill=p[1])
    return im
