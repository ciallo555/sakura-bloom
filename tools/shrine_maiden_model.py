"""Build the shared NPC and player shrine keeper: Bedrock per-face UVs and original silk artwork."""
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import json
from PIL import Image
from maiden_silk import tile

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "src/generated/resources/assets/sakura_bloom/ysm/shrine_maiden"
ATLAS = 1024
DENSITY = 4


class Maiden:
    def __init__(self):
        self.atlas = Image.new("RGBA", (ATLAS, ATLAS))
        self.cursor = (1, 1, 0)
        self.bones = []
        self.by_name = {}
        self.regions = {}

    def bone(self, name, parent, pivot, rotation=None):
        node = {"name": name, "pivot": list(pivot)}
        if parent: node["parent"] = parent
        if rotation: node["rotation"] = list(rotation)
        self.bones.append(node)
        self.by_name[name] = node

    def material(self, kind, size):
        # A UV net with explicit texel extents lets small facial features retain their shape
        # on both the Bedrock model and the client-side Minecraft mesh.
        w,h,d = (max(1,round(n*DENSITY)) for n in size)
        key = kind,w,h,d
        if key in self.regions: return self.regions[key]
        x,y,band = self.cursor
        width,height = 2*(w+d),h+d
        if x+width >= ATLAS: x,y,band = 1,y+band+1,0
        if y+height >= ATLAS: raise ValueError("Keeper texture atlas is full")
        self.cursor = x+width+1,y,max(band,height)
        regions = {}
        for face,dx,dy,fw,fh in (("up",d,0,w,d),("down",d+w,0,w,d),
            ("east",0,d,d,h),("north",d,d,w,h),("west",d+w,d,d,h),("south",2*d+w,d,w,h)):
            self.atlas.paste(tile(kind,fw,fh,face),(x+dx,y+dy))
            regions[face] = {"uv":[x+dx,y+dy],"uv_size":[fw,fh]}
        self.regions[key] = regions
        return regions

    def box(self,bone,origin,size,kind):
        self.by_name[bone].setdefault("cubes", []).append({
            "origin":list(origin), "size":list(size), "uv":self.material(kind,size)})

    def geometry(self,identifier,bones):
        return {"format_version":"1.12.0","minecraft:geometry":[{
            "description":{"identifier":"geometry.sakura_bloom."+identifier,"texture_width":ATLAS,"texture_height":ATLAS,
                           "visible_bounds_width":4,"visible_bounds_height":5,"visible_bounds_offset":[0,1.5,0]},
            "bones":bones}]}


def build():
    m = Maiden()
    bone,box = m.bone,m.box
    bone("Root",None,(0,0,0))
    bone("Body","Root",(0,24,0))
    bone("Head","Body",(0,42,0))
    box("Body",(-4.8,24,-2.8),(9.6,16,5.6),"bodice")
    box("Body",(-2.3,39,-1.8),(4.6,4,4.2),"skin")
    box("Body",(-5.1,21.7,-3.4),(10.2,5,6.8),"obi")
    box("Body",(-2.6,23.1,-3.9),(5.2,.7,.8),"filigree")
    box("Body",(-.85,22.8,-4.3),(1.7,1.5,.65),"petal")
    box("Body",(-2,23,3.3),(4,3.7,1.7),"bow")

    # Rounder hairline wraps an inset jaw, with five asymmetrical locks over the brow.
    box("Head",(-7.5,44.7,-5.4),(15,10.5,10.4),"face")
    box("Head",(-7.0,42.9,-5.33),(14,1.8,10.1),"jaw")
    box("Head",(-6.48,42.2,-5.12),(12.96,.7,9.6),"chin")
    box("Head",(-7.7,52.4,-5.5),(15.4,4.4,11.6),"pearl")
    box("Head",(-6.4,56,-4.4),(12.8,1.35,9.4),"pearl")
    box("Head",(-7.7,43.4,3.9),(15.4,11.5,3.3),"underside")
    for index,(px,py,width,length,angle) in enumerate((
            (-5.8,55.5,2.25,6.1,-12),(-3.8,55.9,2.9,5.1,-10),(-1.3,56,3,5.7,-8),
            (1.2,56,2.5,4.8,9),(3.4,55.8,2.8,5.6,14),(5.8,55.5,2.2,6.3,15))):
        name="Forelock"+str(index)
        bone(name,"Head",(px,py,-4.7),(1,0,angle))
        box(name,(px-width/2,py-length,-5.99),(width,length,1.6),"fringe")
        box(name,(px-width*.34,py-length-.68,-5.92),(width*.68,1,1.35),"fringe")

    bone("BackHair","Head",(0,52,4.2),(3,0,0))
    box("BackHair",(-6.8,30,4.65),(13.6,22.4,3.2),"pearl")
    box("BackHair",(-5.6,25.4,5.4),(11.1,6,2.7),"pearl")
    box("BackHair",(-3.3,22.9,5.7),(6.6,3.2,2.2),"pearl")

    for side,s in (("Left",1),("Right",-1)):
        def span(x,width): return x if s==1 else -x-width
        def part(name,x,y,z,w,h,d,mat):
            box(name,(span(x,w),y,z),(w,h,d),mat)
        def joint(name,parent,x,y,z,rx=0,ry=0,rz=0):
            bone(name,parent,(s*x,y,z),(rx,s*ry,s*rz))
        lock=side+"Lock"
        joint(lock,"Head",6.5,53.1,-1.8,2,-3,1)
        part(lock,6.0,42.5,-4.35,2.5,11.8,3.65,"pearl")
        part(lock,6.65,39.1,-4.05,2.05,4.3,3.1,"pearl")
        part(lock,7.02,37.65,-3.8,1.35,2.1,2.15,"fringe")
        plume=side+"Fall"
        joint(plume,"BackHair",6.8,51.8,3.1,4,-3,1)
        part(plume,6.1,39.2,2.1,3.5,12.8,4.05,"pearl")
        part(plume,7.45,32,2.5,3.9,8.35,3.55,"pearl")
        part(plume,8.65,26.5,2.85,3.5,6.5,3,"pearl")
        part(plume,9.4,23.8,3.4,2.15,3.15,2.35,"pearl")

        # Flat folded silk loops and asymmetric long ribbon ends sit above each ear.
        for j,(dx,ang) in enumerate(((-1.14,-26),(1.14,28))):
            name=side+"Bow"+str(j)
            joint(name,"Head",6+dx,53.35,-5.95,0,-8,ang)
            part(name,5.15+dx,52.83,-6.5,.63,2.05,.72,"bow")
            part(name,5.15+dx,54.45,-6.52,1.85,.62,.72,"crimson")
            part(name,6.4+dx,52.83,-6.52,.62,2.05,.72,"bow")
            part(name,5.6+dx,52.65,-6.52,1.05,.56,.72,"bow")
        part("Head",5.65,52.7,-6.62,1.2,1.12,.85,"bow")
        joint(side+"Ribbon","Head",6.8,52.3,-3.2,0,0,6)
        part(side+"Ribbon",6.5,46.5,-3.76,.75,6,.75,"petal")
        part(side+"Ribbon",6.65,45.4,-3.82,.5,1.2,.6,"filigree")

        # The short formal over-robe reveals the crossed white collar and a woven stole.
        panel=side+"Vest"
        joint(panel,"Body",3.7,39.8,-2.5,0,0,4)
        part(panel,2.45,26.15,-3.45,3.3,13.8,1.5,"crimson")
        part(panel,2.2,25.65,-3.76,1.65,14.25,.8,"stole")
        arm,fore=side+"Arm",side+"ForeArm"
        joint(arm,"Body",5.55,38.9,0,0,0,6)
        part(arm,4.45,31.1,-1.85,3.8,8.3,4.5,"coat")
        part(arm,4.25,36,-2.15,4.2,3.4,5.15,"crimson")
        part(arm,4.55,31.1,-2.25,3.8,1.25,4.65,"hem")
        joint(fore,arm,6.9,32,0)
        part(fore,4.5,23.7,-2.9,5.45,8.9,6.85,"sleeve")
        part(fore,4.98,22.7,2.05,5.1,7.6,2.35,"sleeve")
        part(fore,4.35,21.9,-3.14,5.85,2.35,7.45,"hem")
        part(fore,5.17,20.3,-2.2,3.75,2.6,4.7,"skin")
        joint(side+"HandLocator",fore,7,20.7,-.45)
        leg=side+"Leg"
        joint(leg,"Root",2.8,24,0)
        part(leg,.05,3.7,-2.65,5.5,20.4,5.9,"skirt")
        part(leg,.8,1.55,-2.5,4.5,3.5,5.5,"tabi")
        part(leg,.57,0,-3.4,5.1,1.6,7.1,"sandal")
        part(leg,1.4,1.15,-3.05,3.2,.85,1.65,"bow")
        skirt=side+"Hakama"
        joint(skirt,"Body",1.9,24,0,0,0,4)
        part(skirt,-.15,5.6,-3.96,5.9,18.15,7.95,"skirt")
        part(skirt,4.85,4.6,-3.5,1.85,10.9,6.9,"skirt")
        part(skirt,1.25,5.35,-4.02,1.2,16.55,.85,"crimson")
        part(skirt,4.2,6.5,-3.87,1.15,13.8,1.15,"crimson")
        tail=side+"ObiTail"
        joint(tail,"Body",2,24,4,8,0,12)
        part(tail,.5,13.8,4.2,2.7,10.4,1,"stole")
    # A gilt comb with an open fan silhouette and a tiny flower of white enamel.
    bone("Comb","Head",(0,55,-4.2),(-6,0,0))
    box("Comb",(-3.25,54.2,-5.85),(6.5,1,1.2),"filigree")
    for n,angle in enumerate((-47,-25,0,25,47)):
        rib="CombRay"+str(n)
        bone(rib,"Comb",(0,54.3,-5.3),(0,0,angle))
        h=4.0+(2-abs(n-2))*.65
        box(rib,(-.27,54.35,-5.65),(.54,h,1),"filigree")
        box(rib,(-.55,53.95+h,-5.85),(1.1,.85,1.1),"petal")
    box("Comb",(-1.35,54.55,-6.18),(2.7,1.4,.72),"filigree")
    box("Comb",(-.52,54.8,-6.56),(1.04,1.1,.68),"petal")
    return m


def anim(length,bones,loop=True):
    return {"loop":loop,"animation_length":length,"bones":{n:{"rotation":r} for n,r in bones.items()}}


def save():
    m=build()
    files={}
    def put(path,data):
        files[path]=(json.dumps(data,ensure_ascii=False,indent=2)+"\n").encode("utf8")
    prop={"height_scale":.5,"width_scale":.5,"free":True,"extra_animation":{"extra0":"祈愿 · Prayer"}}
    put("ysm.json",{"spec":2,"metadata":{"name":"守樱巫女 · Shrine Keeper","authors":[{"name":"Sakura Bloom","role":"Model & art"}],
                "license":{"type":"All Rights Reserved"},"tips":"银发碧瞳的守樱巫女，佩金扇栉，着梅绣绯袴。"},
                    "properties":prop,"files":{"player":{"model":{"main":"models/main.json","arm":"models/arm.json"},
                    "animation":{"main":"animations/main.animation.json"},"texture":["textures/keeper.png"]}}})
    put("models/main.json",m.geometry("shrine_maiden",m.bones))
    arms=[]
    for b in m.bones:
        if any(s in b["name"] for s in ("Arm","HandLocator")):
            arm=dict(b)
            if arm.get("parent")=="Body": del arm["parent"]
            arms.append(arm)
    put("models/arm.json",m.geometry("shrine_maiden_arms",arms))
    walk={};run={}
    for side,s in (("Left",1),("Right",-1)):
        for part,mag in (("Leg",24),("Arm",-16),("Hakama",9),("ObiTail",-5)):
            walk[side+part]=[f"math.sin(query.anim_time * 480) * {mag*s}",0,0]
            run[side+part]=[f"math.sin(query.anim_time * 620) * {mag*s*1.45}",0,0]
    idle={"Body":["math.sin(query.anim_time * 125) * 0.9",0,0],"Head":["query.target_x_rotation","query.target_y_rotation",0],
          "BackHair":["math.sin(query.anim_time * 95) * 2",0,0]}
    pray={"Body":[8,0,0],"Head":[14,0,0],"RightArm":[-44,5,12],"LeftArm":[-44,-5,-12],
          "RightForeArm":[-38,22,18],"LeftForeArm":[-38,-22,-18]}
    put("animations/main.animation.json",{"format_version":"1.8.0","animations":{
        "idle":anim(3,idle),"gui":anim(3,idle),"walk":anim(1,walk),"run":anim(1,run),
        "sneak":anim(2,pray),"extra0":anim(3,pray),
        "swing_hand":anim(.35,{"RightArm":{"0.0":[0,0,0],"0.12":[-58,12,0],"0.35":[0,0,0]}},False)}})
    image=BytesIO();m.atlas.save(image,"PNG")
    files["textures/keeper.png"]=image.getvalue()
    for path,data in files.items():
        f=PACK/path
        f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(data)
    target=ROOT/"build/libs/sakura-bloom-shrine-maiden-ysm.zip"
    target.parent.mkdir(parents=True,exist_ok=True)
    with ZipFile(target,"w") as z:
        for path,data in sorted(files.items()):
            entry=ZipInfo(path,(2020,1,1,0,0,0));entry.compress_type=ZIP_DEFLATED
            z.writestr(entry,data)
    print(f"{len(m.bones)} bones, {sum(len(b.get('cubes',[])) for b in m.bones)} cubes, {target}")


if __name__=="__main__":
    save()
