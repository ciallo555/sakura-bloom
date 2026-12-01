"""Original box-UV geometry and fitted pixel paintings for the cherry-forest spirits."""
from pathlib import Path
from random import Random
import json
from PIL import Image, ImageDraw, ImageColor

ASSETS = Path(__file__).resolve().parents[1] / "src/generated/resources/assets/sakura_bloom"
SKINS = {
    "dusk_fox": ("#352332","#603a49","#96555c","#c58277","#ffe2a0"),
    "ink_wolf": ("#232531","#373e51","#60697d","#a4aaad","#99f6e1"),
    "gloom_hare": ("#382d43","#564254","#8d6578","#c798a6","#ffd5dd"),
    "veil_sentinel": ("#322c35","#51404a","#8d6554","#cfa681","#bbf8cd"),
    "lantern_guardian": ("#442540","#693548","#a84d48","#e6a46a","#fff0a5"),
    "moonlit_guardian": ("#273347","#364e60","#4e7c83","#a1c2b5","#cdf6df"),
    "vermilion_guardian": ("#35262f","#632f3c","#a44941","#dfa36a","#ffd57c"),
    "ashen_guardian": ("#302b40","#4d425e","#746882","#b09eb6","#f3e2ff"),
}
PARCHMENT=("#a77e6d","#c19d81","#e2c4a2","#ffe2b8")
BRASS=("#624648","#926448","#bc8c50","#f6ce83")
IRON=("#353443","#535563","#828b97","#c3c6bd")
BONE=("#947d85","#b6a39f","#ddc7b5","#ffead1")

def mix(a,b,weight):
    c1=ImageColor.getrgb(a) if isinstance(a,str) else a
    c2=ImageColor.getrgb(b) if isinstance(b,str) else b
    return tuple(round(left*(1-weight)+right*weight) for left,right in zip(c1,c2))

def pelt(tile, glowmap, spirit, kind, face):
    w,h=tile.size
    dark,mid,base,pale,fire=SKINS[spirit]
    warm=mix(base,pale,.7)
    grad=mix(mid,base,.4)
    tile.paste(grad if face in ("front","top") else mid,(0,0,w,h))
    brush=ImageDraw.Draw(tile); emission=ImageDraw.Draw(glowmap)
    glowmap.paste((0,0,0,0),(0,0,w,h))
    rng=Random(sum(map(ord,spirit+face+kind))+w*131+h)
    for n in range(max(2,w*h//18)):
        x,y=rng.randrange(w),rng.randrange(h)
        brush.line((x,y,x+1,y+1),fill=rng.choice((mid,grad,mix(base,mid,.36))))
    if kind in ("mane","tip","muzzle") and face not in ("top","bottom"):
        for x in range(w):
            hem=h//2+(x//2*3)%max(2,h//3)
            brush.line((x,hem,x,h-1),fill=warm if kind!="mane" else mix(base,pale,.45))
            if x%3==0:brush.point((x,hem+1),fill=pale)
    if kind=="head" and face in ("front","side"):
        cy=h//2
        # Mirror the brow strokes and taper the cheeks into the nose.
        for sign,edge in ((1,0),(-1,w-1)):
            def stroke(points,color,width=1):
                brush.line([(edge+sign*x,y) for x,y in points],fill=color,width=width)
            if face=="front":
                stroke([(0,cy-3),(1,cy-3),(3,cy-2)],dark)
                stroke([(1,cy+3),(2,cy+2),(4,cy+2),(5,cy+3)],warm)
                stroke([(0,cy+3),(2,cy+4),(4,cy+4)],mix(grad,base,.6))
            ex=edge+sign*max(1,w//6)
            brush.line((ex,cy,ex+sign*2,cy), fill=dark, width=2)
            brush.line((ex,cy,ex+sign,cy),fill=fire)
            emission.line((ex,cy,ex+sign,cy),fill=mix(dark,fire,.32))
        if face=="front" and spirit=="ink_wolf":
            brush.polygon([(w//2-2,0),(w//2+1,0),(w//2,3)],fill=pale)
        if face=="front" and spirit=="gloom_hare":
            brush.line((w//2-1,1,w//2-1,2,w//2,3,w//2+1,3), fill=BONE[2])
    if kind=="ear":
        brush.rectangle((0,0,w-1,h-1),fill=mix(base,"#d69491",.4))
        brush.line((1,h-2,1,1),fill=pale)

def tile(kind, w, h, face, colors):
    dark,mid,base,light,shine=colors
    palette = {"paper":PARCHMENT,"ivory":BONE,"brass":BRASS,"iron":IRON,"straw":BRASS}.get(kind,(dark,mid,base,light))
    a,b,c,d=palette
    color=b if face in ("side","bottom") else c
    if kind in ("ink","hoof","nose"): color=dark
    if kind in ("fur","head","mane","robe","feather","face","shell"): color=mid
    if kind in ("flame","lantern"): color="#f7c775"
    im=Image.new("RGB",(w,h),color)
    gl=Image.new("RGBA",(w,h))
    p=ImageDraw.Draw(im); e=ImageDraw.Draw(gl)
    rng=Random(w*271+h*73+sum(map(ord,face+kind)))
    def mark(x,y,fill):
        p.point((x,y),fill=fill)
    def glow(x,y,fill):
        mark(x,y,fill);e.point((x,y),fill=fill)
    if kind in ("fur","mane","head","face","feather","tip"):
        for _ in range(max(1,w*h//10)):
            x=rng.randrange(w); y=rng.randrange(h)
            p.line((x,y,x+(face!="front"),y+1),fill=rng.choice((b if color!=b else a,c)))
        if kind in ("mane","tip","feather") and face not in ("top","bottom"):
            for x in range(1,w,3):
                y=max(0,h-2-(x//3%3))
                p.line((x,y,x+1,h),fill=d)
        if kind in ("head","face") and face=="side" and w>3:
            for ex in (1,w-2):
                glow(ex,h//2,shine)
        if kind in ("head","face") and face=="front":
            cy=h//2
            for edge,sign in ((0,1),(w-1,-1)):
                p.line((edge,cy-2,edge+sign*2,cy-1),fill=a)
                glow(edge+sign,cy,shine)
                glow(edge+sign*2,cy,shine)
                p.line((edge,cy+2,edge+sign*2,cy+3),fill=d)
            if w>=7: mark(w//2,1,d)
    elif kind in ("robe","silk","armor","wood","straw","cord","paper","boot","shell"):
        # The hem, paper fibres and lacing follow each visible face rather than atlas-wide noise.
        for _ in range(w*h//15):
            x,y=rng.randrange(w),rng.randrange(h)
            p.line((x,y,x+(kind in ("armor","paper","wood")),y+(kind not in ("armor","paper","wood"))),fill=b if color!=b else c)
        if face not in ("top","bottom"):
            if kind in ("robe","silk","boot"):
                for x in range(1,w,4):
                    p.line((x,h//2,x,h-2),fill=b if kind=="silk" else a)
                p.line((0,h-2,w,h-2),fill=d)
                if kind=="robe" and face=="front" and w>=7:
                    p.line((1,0,w//2,3,w-2,0),fill=d)
                    p.line((w//2,4,w//2-2,6),fill=c)
            if kind in ("armor","shell"):
                for y in range(1,h,3):
                    p.line((0,y,w-1,y),fill=a)
                    for x in range((y//3)%2,w,3): mark(x,y+1,d)
            if kind in ("straw","wood"):
                for y in range(1,h,3):
                    p.line((1,y,max(1,w-2),y),fill=b)
            if kind=="cord":
                for y in range(h): mark(y%max(1,w),y,d)
        if kind=="paper" and w>=3 and h>=5 and face=="front":
            p.line((w//2,1,w//2,h-2),fill="#99524e")
            p.line((1,2,w-2,2),fill="#99524e")
            mark(w//2-1,h-2,"#a65354"); mark(w-2,h-3,"#a65354")
    elif kind=="lantern":
        if face not in ("top","bottom"):
            p.line((0,0,w-1,0),fill=a);p.line((0,h-1,w-1,h-1),fill=a)
            for y in range(2,h-1,3): p.line((0,y,w-1,y),fill="#ba814e")
            for y in range(1,h-1):
                for x in range(1,w-1):
                    if y%3!=2:
                        highlight=(x+y//3)%5==0
                        mark(x,y,"#ffe5a0" if highlight else "#f5bd70")
                        e.point((x,y),fill=(104,70,30,255) if highlight else (73,42,16,255))
            p.line((0,0,0,h-1),fill=BRASS[1])
            p.line((w-1,0,w-1,h-1),fill=BRASS[1])
    elif kind=="mirror":
        for y in range(h):
            for x in range(w):
                col=(mid,base,light)[(x+y//2)//3%3]
                mark(x,y,col)
                if x+y==3: glow(x,y,light)
    elif kind=="flame":
        for y in range(h):
            for x in range(w):
                glow(x,y,shine if y<h//2 else light)
    else:
        p.line((0,0,w-1,0),fill=d if kind not in ("ink","hoof","nose") else b)
        if h>2:p.line((0,h-1,w-1,h-1),fill=b)
    return im,gl

class Rig:
    def __init__(self, name):
        self.name=name
        self.bones={}
        self.atlas=Image.new("RGBA",(512,1024))
        self.glow=Image.new("RGBA",self.atlas.size)
        self.cursor=(1,1,0)
        self.uvs={}
        self.animal=name in ("dusk_fox","ink_wolf","gloom_hare")
    def joint(self,name,parent,x,y,z,rot=(0,0,0)):
        # Pivots use absolute Y-up units. Box coordinates below are relative to the pivot.
        assert not parent or parent in self.bones
        self.bones[name]={"name":name,"pivot":[x,y,z],"cubes":[]}
        if parent:self.bones[name]["parent"]=parent
        if any(rot):self.bones[name]["rotation"]=rot
        return name
    def uv(self,kind,w,h,d):
        key=(kind,w,h,d)
        if key in self.uvs:return self.uvs[key]
        x,y,band=self.cursor
        if x+2*(w+d)>self.atlas.width-1:x,y,band=1,y+band+1,0
        assert y+d+h<self.atlas.height,(self.name,key)
        self.cursor=x+2*(w+d)+1,y,max(band,d+h)
        for dx,dy,fw,fh,face in ((d,0,w,d,"top"),(d+w,0,w,d,"bottom"),(0,d,d,h,"side"),(d,d,w,h,"front"),(d+w,d,d,h,"side"),(2*d+w,d,w,h,"back")):
            im,gl=tile(kind,fw,fh,face,SKINS[self.name])
            if self.animal and kind in ("muzzle","ear","fur","head","tip","mane"):
                pelt(im,gl,self.name,kind,face)
            self.atlas.paste(im,(x+dx,y+dy))
            self.glow.paste(gl,(x+dx,y+dy))
        self.uvs[key]=[x,y]
        return [x,y]
    def box(self,bone,x,y,z,w,h,d,kind):
        node=self.bones[bone]
        px,py,pz=node["pivot"]
        if self.animal:
            u,v=self.uv(kind,w*2,h*2,d*2)
            # This is the same six-face UV net that BoxGeometry bakes for the shrine keeper.
            tw,th,td=w*2,h*2,d*2
            uv={face:{"uv":[u+sx,v+sy],"uv_size":[fw,fh]} for face,sx,sy,fw,fh in (
                ("up",td,0,tw,td),("down",td+tw,td,tw,-td),("east",0,td,td,th),
                ("north",td,td,tw,th),("west",td+tw,td,td,th),("south",2*td+tw,td,tw,th))}
        else:
            uv=self.uv(kind,w,h,d)
        node["cubes"].append({"origin":[px+x,py+y,pz+z],"size":[w,h,d],"uv":uv})
    def save(self):
        top=self.cursor[1]+self.cursor[2]+1
        height=1<<(top-1).bit_length()
        desc={"identifier":"geometry.sakura_bloom."+self.name,"texture_width":self.atlas.width,"texture_height":height}
        mesh={"format_version":"1.12.0","minecraft:geometry":[{"description":desc,"bones":list(self.bones.values())}]}
        folder=ASSETS/"models/entity"
        folder.mkdir(parents=True,exist_ok=True)
        (folder/(self.name+".json")).write_text(json.dumps(mesh,indent=2)+"\n",encoding="utf-8")
        for im,suffix in ((self.atlas,""),(self.glow,"_eyes")):
            im.crop((0,0,self.atlas.width,height)).save(ASSETS/("textures/entity/"+self.name+suffix+".png"),optimize=True)

def animal(name):
    r=Rig(name); j=r.joint; box=r.box
    hare=name=="gloom_hare"; wolf=name=="ink_wolf"
    if hare:
        body=j("body",None,0,5,0,(-12,0,0))
        box(body,-3,-3,-4,6,7,9,"fur")
        box(body,-2,-2,4,4,4,4,"tip")
        head=j("head","body",0,9,-3)
        box(head,-3,-2,-4,6,5,5,"head")
        box(head,-1,-1,-5,2,2,1,"ivory")
        box(head,-1,0,-5.5,2,1,1,"nose")
        for s,k in ((1,"L"),(-1,"R")):
            ear=j("ear"+k,head,s*1.6,12,-3,(-14 if s==1 else -32,s*6,s*12))
            box(ear,-1,0,-1,3,7,2,"fur")
            box(ear,-.4,1,-1.3,1,5,1,"ear")
            box(ear,-.5,7,-.7,2,2,2,"ivory")
            box(ear,-.2,9,-.4,1,1,1,"flame")
            foot=j("rear"+k,body,s*2.5,5,3)
            box(foot,-2,-4,-2,4,6,5,"fur")
            box(foot,-1.6,-5,-5,3,2,7,"boot")
            paw=j("front"+k,body,s*2,4,-3)
            box(paw,-1,-4,-1.5,2,4,3,"tip")
        box(head,-1,1.7,-4.3,2,1,1,"brass")
    else:
        hip,neck=(10,13) if wolf else (8,10)
        body=j("body",None,0,hip,0)
        box(body,-4,-2,-7,8,7,15,"fur")
        box(body,-3,-2.5,-6,6,3,10,"mane" if wolf else "tip")
        head=j("head",body,0,neck,-6)
        box(head,-4,-2,-6,8,6,7,"head")
        box(head,-2,-2,-9,4,3,4,"muzzle")
        box(head,-1.5,-.2,-9.5,3,1,1,"nose")
        for s,k in ((1,"L"),(-1,"R")):
            ear=j("ear"+k,head,3*s,neck+3,-7,(-5,0,s*(8 if wolf else 16)))
            box(ear,-1.5,0,-1.5,3,3,3,"fur")
            box(ear,-1,3,-1,2,2,2,"tip")
            box(ear,-.5,1,-1.65,1,2,1,"ear")
            cheek=j("cheek"+k,head,s*3.5,neck,-7,(0,s*7,s*29))
            box(cheek,-1,-3,-2,3,5,4,"mane")
            if not wolf: box(cheek,-.6,-3.5,-2.3,2,2,2,"ivory")
            for label,z in (("front",-4.5),("rear",5)):
                leg=j(label+k,body,s*2.8,hip+1,z)
                box(leg,-1.5,-hip+1,-1.5,3,hip,3,"fur")
                box(leg,-1.5,-hip-1,-2.4,3,3,4,"hoof")
            if wolf:
                for index in range(3):
                    spine=j("ruff"+k+str(index),body,s*(3.3+.25*index),hip+4,(-6+index*2),(-25,0,s*(30-index*4)))
                    box(spine,-1,-5,-1.5,3,8-index,3,"mane")
                box(head,s*1.7-.5,-3.7,-7.5,1,3,1,"ivory")
        if wolf:
            box(body,-4.4,-2,-6,9,7,3,"cord")
            box(body,-2,-4,-6.4,4,3,2,"iron")
        else:
            box(head,-1,2,-6.3,2,1,1,"paper")
        for idx,angle in enumerate((0,) if wolf else (-32,0,32)):
            tail=j("tail"+str(idx),body,angle/45,hip+1,7,(-30 if wolf else -34,angle,0))
            box(tail,-2,-2,0,4,4,5,"fur")
            box(tail,-2.5,-2.5,4,5,5,6,"mane" if wolf else "fur")
            box(tail,-1.5,-1.5,10,3,3,4,"tip" if wolf else "ivory")
            if not wolf:box(tail,-.8,-.8,14,2,2,1,"flame")
    r.save()

def guardian(theme):
    name=theme+"_guardian" if theme!="veil" else "veil_sentinel"
    r=Rig(name); j=r.joint; box=r.box
    lantern=theme=="lantern"; moon=theme=="moonlit"; oni=theme=="vermilion"; ash=theme=="ashen"; sent=theme=="veil"
    body=j("body",None,0,15,0)
    shoulder,wide=(30,8) if oni else (30,6) if ash else (28,6) if moon else (26,7) if lantern else (24,6)
    box(body,-wide,0,-3,wide*2,shoulder-14,7,"armor" if oni or sent else "robe")
    box(body,-wide-.3,1,-3.4,wide*2+1,3,8,"wood" if sent else "silk")
    box(body,-2,1.6,-4.2,4,2,1,"brass")
    neck=shoulder+1
    head=j("head",body,0,neck,-.5)
    for side,label in ((-1,"R"),(1,"L")):
        leg=j("leg"+label,body,side*(3.6 if oni else 3),15,0)
        box(leg,-2,-12,-2,4,13,5,"armor" if sent else "robe")
        box(leg,-2.5,-15,-3.5,5,4,7,"boot")
        if sent:
            box(leg,-2.5,-8,-2.4,5,3,5,"brass")
        arm=j("arm"+label,body,side*(wide+1),shoulder,-.2,(0,0,side*(7 if oni else 3)))
        if sent:
            box(arm,-2,-5,-2,4,6,4,"wood")
            box(arm,-3,-8,-2.5,6,3,5,"iron")
            box(arm,-3,-14,-3,6,6,6,"armor")
        else:
            armw=7 if oni else 5
            box(arm,-armw/2,-11,-2.5,armw,12,5,"armor" if oni else "robe")
            box(arm,-armw/2-.5,-11,-3,armw+1,5,6,"armor" if oni else "silk")
            box(arm,-2,-14,-2,4,4,4,"fur" if oni else "boot")
        if lantern:
            # Paired lanterns hang at different lengths from an arched shoulder yoke.
            box(body,side*10-5,12,-.7,10,2,3,"wood")
            box(body,side*15-1.4,11,-1,3,2,3,"brass")
            chain=j("stream"+label,body,side*15,26,-.5,(0,0,side*3))
            drop=5 if side==1 else 8
            box(chain,-.5,-drop,-.5,1,drop,1,"cord")
            box(chain,-2,-drop-1,-2,4,1,4,"brass")
            box(chain,-2.5,-drop-5,-2.5,5,4,5,"lantern")
            box(chain,-2,-drop-6,-2,4,1,4,"wood")
            box(chain,-.5,-drop-9,-.5,1,3,1,"cord")
        elif oni:
            # Lamellar sode rise in three overlapping plates with outward swept rims.
            for n in range(3):
                box(arm,-4+side*(2-n)*.7,-4+n*2,-4,8,2,8,"armor")
            horn=j("horn"+label,head,side*4.2,neck+7,0,(-8,0,-side*32))
            box(horn,-1.5,0,-1.5,3,5,3,"brass")
            box(horn,-.8,5,-1,2,3,2,"ivory")
            box(horn,-.4,8,-.4,1,2,1,"ivory")
            box(head,side*2.6-.5,.8,-6.5,1,3,1,"ivory")
            plate=j("tasset"+label,body,side*5.4,18,.2,(0,0,side*8))
            box(plate,-2.5,-10,-3,5,10,6,"armor")
        elif ash:
            wing=j("wing"+label,body,side*4.7,shoulder,3,(0,side*-12,side*13))
            box(wing,-2,-2,-1.8,4,5,4,"iron")
            # Each side has an outer leading spar and five stepped flight feathers.
            for n in range(5):
                feather=j("flight"+label+str(n),wing,side*(5.5+n*2.5),shoulder+1+n*.7,3+n*.6,(3+n*2,side*4,side*(20+n*5)))
                length=7+n*2
                box(feather,-1.7,-length,0,3,length+2,2,"feather")
                box(feather,-1,-length-2,.2,2,3,1,"tip")
                if n!=4: box(feather,-1,1,-.3,4,2,3,"feather")
        elif moon:
            hem=j("stream"+label,body,side*4,17,2,(0,0,side*6))
            box(hem,-1,-11,0,3,11,1,"silk")
        else:
            box(arm,-3.5,-3,-3.5,7,4,7,"wood")
            box(arm,-1,-2.7,-4.1,2,2,1,"brass")
    if lantern:
        # The guardian itself is a paper lantern with a pagoda hood and a ring of handles.
        box(head,-4,0,-4,8,2,8,"wood")
        box(head,-5.5,2,-5.5,11,8,11,"lantern")
        box(head,-6.5,10,-6.5,13,1,13,"wood")
        box(head,-5,11,-5,10,2,10,"brass")
        box(head,-3,13,-3,6,2,6,"wood")
        box(head,-1,15,-1,2,2,2,"brass")
        box(head,-3,.5,-5.9,6,2,1,"wood")
        box(body,-3,4,-4.2,6,6,1,"paper")
        for s,side in ((-1,"R"),(1,"L")):
            apron=j("panel"+side,body,s*3,17,-2,(7,0,s*8))
            box(apron,-2.5,-10,-2,5,10,2,"robe")
            box(apron,-2,-12,-1.8,4,2,2,"silk")
        box(head,-3.6,4,-5.8,2,2,1,"wood")
        box(head,1.6,4,-5.8,2,2,1,"wood")
    elif moon:
        # A low, layered sugegasa shelters a long ivory heron mask.
        box(head,-3.5,-.5,-4,7,7,7,"face")
        box(head,-2.5,1,-6.5,5,2,3,"ivory")
        box(head,-1.5,.5,-9,3,2,3,"ivory")
        box(head,-.5,.6,-10.5,1,1,2,"brass")
        hat=j("hat",head,0,neck+6,.2,(6,0,-5))
        for tier,w in enumerate((20,16,12,8,4)):
            box(hat,-w/2,tier,-w/2,w,1,w,"straw")
        box(hat,-1,5,-1,2,1,2,"brass")
        oar=j("oar","armR",-7,shoulder-12,-3,(-7,-4,30))
        box(oar,-.65,-12,-.6,2,29,2,"wood")
        box(oar,-1.6,16,-.7,4,3,2,"cord")
        box(oar,-2.5,18,-.7,6,7,2,"straw")
        box(oar,-1.5,25,-.7,4,2,2,"wood")
        box(body,-5,7,-4.3,5,2,2,"cord")
        for row in range(3):
            box(body,-6+row*2.8,9-row*2.3,-4.3,3,2,1,"straw")
        box(body,4,-.5,-2,4,5,4,"straw")
        box(body,4.2,4,-1.9,4,1,4,"cord")
    elif oni:
        box(head,-5,0,-4.5,10,8,9,"face")
        box(head,-4,0,-6,8,3,3,"mane")
        box(head,-5.5,6,-5,11,2,10,"armor")
        box(head,-4.5,8,-4.5,9,2,9,"ink")
        box(head,-2,-.8,-6.4,4,1,1,"ivory")
        club=j("kanabo","armR",-9,shoulder-12,-3,(-9,0,30))
        box(club,-1.2,-3,-1.2,2,12,2,"cord")
        box(club,-2.2,8,-2.2,4,11,4,"wood")
        for y in (10,14,18): box(club,-2.5,y,-2.5,5,1,5,"iron")
    elif ash:
        # An octagonal-backed polished mirror replaces the face.
        box(head,-4,0,-3,8,10,6,"ink")
        box(head,-5,2,-3.5,10,6,7,"brass")
        box(head,-3.5,1,-4,7,8,2,"iron")
        box(head,-4.5,3,-4.4,9,4,2,"mirror")
        box(head,-3.5,2,-4.3,7,6,1,"mirror")
        box(head,-2.5,1,-4.2,5,8,1,"mirror")
        box(head,-1,10,-1,2,4,2,"feather")
        for x in (-4,4): box(body,x-.5,6,-3.6,2,8,1,"feather")
    else:
        box(head,-4,0,-4,8,7,7,"wood")
        box(head,-5,4,-5,10,2,9,"iron")
        box(head,-3.5,1,-4.3,7,3,1,"ink")
        box(head,-2.5,2,-4.6,5,1,1,"flame")
        box(head,-1.5,7,-1.5,3,2,3,"brass")
        box(body,-4.5,3,-3.4,9,6,1,"wood")
        box(body,-2.5,3,-4.3,5,6,1,"paper")
        # Lacquered sentry frame with two independently mounted tally pennants.
        for side in (-1,1):
            box(body,side*4-.6,8,2,2,15,2,"wood")
            box(body,side*4-1.5,16,1.8,4,6,1,"paper")
        for x in (-4,3): box(body,x,10,-2,2,3,4,"iron")
    r.save()

if __name__=="__main__":
    for name in ("dusk_fox","ink_wolf","gloom_hare"):
        animal(name)
    for theme in ("veil","lantern","moonlit","vermilion","ashen"):
        guardian(theme)
