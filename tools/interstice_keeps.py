"""Four Japanese castle compounds for the boss sites in the Interstice."""
from nbtlib import Byte, Compound, Double, Float, Int, List, String

from generate_shrines import Blueprint, reward_chest
from interstice_layouts import MC, M, THEMES_BY_NAME, beam, floor, ladder, post, trim
from timber_architecture import close_eaves, hanging_cloth, roof, wall


PALETTES = {
    # Broad fields of tile, outer tile course, banners, masonry inset.
    "lantern": ("gray", "pink", "pink", "quartz_bricks"),
    "moonlit": ("cyan", "light_gray", "light_blue", "prismarine_bricks"),
    "vermilion": ("black", "red", "red", "red_nether_bricks"),
    "ashen": ("black", "gray", "purple", "polished_blackstone_bricks"),
}


def plinth(b, t):
    # Clear the pre-existing ordinary building at this site; the roads and their
    # elevations outside the 32-square court belong to the surrounding wards.
    b.fill((13, 5, 13), (44, 24, 44), MC+"air")
    floor(b,t,14,26,44,32,4)
    floor(b,t,26,14,32,44,4)
    for y in range(2, 15):
        inset = 5 - (y-2)//3
        for z in range(inset, 59-inset):
            clipped = max(0, 5-min(z-inset,58-inset-z))
            left, right = inset+clipped, 58-inset-clipped
            if y in (13,14):
                b.fill((left,y,z),(right,y,z),MC+("polished_deepslate" if y==13 else t.paving))
            else:
                for x in range(left, right+1):
                    depth=min(x-left,right-x,z-inset,58-inset-z)
                    if depth>1 or abs(x-29)<4 or abs(z-29)<4:
                        continue
                    streak=(x*31+z*23+(y//2)*11)%13
                    stone = "cobbled_deepslate" if streak<2 else "deepslate_tiles" if y==12 else "deepslate_bricks"
                    b.place(x,y,z,MC+stone)
    # Four approaches meet in a lamp-lit arcade under the castle.
    for z in (17,25,33,41):
        for x in (23,35):
            post(b,t,x,z,3,12)
            b.place(x,4,z,MC+"polished_deepslate")
        beam(b,t,23,z,35,z,12)
        for x in (25,33):
            b.place(x,11,z,MC+"lantern",hanging="true")


def approach_stairs(b,t):
    # Two flights flank the main portal; the procession aisle between them stays level.
    for x in (19,39):
        for step in range(10):
            y,z=5+step,32+step
            b.fill((x-1,y,z),(x+1,y+3,z),MC+"air")
            b.fill((x-1,y-1,z),(x+1,y-1,z),MC+"deepslate_bricks")
            b.fill((x-1,y,z),(x+1,y,z),MC+"polished_deepslate_stairs",facing="south")
        for side in (x-2,x+2):
            b.fill((side,15,37),(side,15,41),t.timber("fence"))


def facade(b,t,x0,z0,x1,z1,y,plate,*,entry=False):
    """White plaster bays, inset screens, dark wainscoting and a continuous lintel."""
    for axis, x, z, length, face in (("x",x0,z0,x1-x0,"north"),("x",x0,z1,x1-x0,"south"),
                                     ("z",x0,z0,z1-z0,"west"),("z",x1,z0,z1-z0,"east")):
        for i in range(length+1):
            px,pz=x+(i if axis=="x" else 0),z+(i if axis=="z" else 0)
            edge=min(i,length-i)
            if entry and face=="south" and abs(i-length//2)<=3:
                wall(b,t,px,pz,axis,y,plate,".",facing=face)
                continue
            stud=edge%6==0
            wall(b,t,px,pz,axis,y,plate,"|" if stud else "w",facing=face)
            if stud:
                continue
            b.place(px,y+1,pz,t.timber("planks"))
            if edge%6 in (2,3,4):
                b.fill((px,y+2,pz),(px,min(y+4,plate-1),pz),M+t.window,facing=face)
            if plate-y>=8:
                b.place(px,plate-3,pz,t.timber("stripped_log"),axis=axis)
                if edge%6 in (2,3,4):
                    b.place(px,plate-2,pz,M+t.wood+"_shoji",facing=face)


def keep(b,t,theme):
    tile,edge,cloth,inset=PALETTES[theme]
    # The main hall is one uninterrupted battlefield. Only the exterior wall bears the galleries.
    floor(b,t,10,5,48,39,14)
    for x in range(13,46):
        for z in range(9,37):
            dx,dz=abs(x-29),abs(z-24)
            rim=max(dx,dz)
            # Octagonal outer ring, four spokes and a small stone dais under the seal.
            material = t.timber("planks")
            if (rim==9 and dx+dz<=13) or (dx+dz==13 and rim<=9):
                material=MC+inset
            if rim<=4 and dx+dz<=6:
                material=MC+"smooth_quartz"
            elif min(dx,dz)==0 and rim<=8:
                material=t.timber("stripped_log")
            b.place(x,14,z,material)
    facade(b,t,12,8,46,36,14,26,entry=True)
    # Carved brackets and hanging lights at the entrance and along the fighting floor.
    for x in (13,19,39,45):
        for z in (9,35):
            post(b,t,x,z,15,26)
            beam(b,t,x-1,z,x+1,z,24)
            for sign in (-1,1):
                b.place(x+sign,23,z,t.timber("stairs"),facing="east" if sign<0 else "west",half="top")
    for x in (16,23,35,42):
        beam(b,t,x,8,x,36,25)
        for z in (12,32):
            b.fill((x,22,z),(x,24,z),MC+"chain",axis="y")
            b.place(x,21,z,MC+"lantern",hanging="true")
    for x in (17,23,35,41):
        hanging_cloth(b,x,23,9,cloth,[("flower","white"),("border","gray")],facing="south")
    # A recessed triptych behind the altar makes the far wall readable from the gate.
    for x in range(25,34):
        b.fill((x,16,8),(x,24,8),t.timber("planks"))
    for x in (25,29,33):
        post(b,t,x,8,15,25)
    beam(b,t,24,9,34,9,24)
    for x in (26,28,30,32):
        hanging_cloth(b,x,23,9,cloth,[("gradient","black"),("flower","white")],facing="south")
    for x in (24,34):
        b.place(x,15,9,MC+"polished_deepslate")
        b.place(x,16,9,M+"hanami_lantern",lit="true")
    for z in (12,18,24,30):
        for x in (14,44):
            b.place(x,15,z,MC+"polished_deepslate")
            b.place(x,16,z,M+"hanami_lantern",lit="true")
    b.place(29,15,24,M+theme+"_altar")
    for x,z in ((27,24),(31,24),(29,22),(29,26)):
        b.place(x,14,z,t.timber("stripped_log"),axis="y")
        b.place(x,15,z,M+"hanami_lantern",lit="false",powered="false")
    roof(b,t,8,4,50,40,27,style="hip",skirt=6,color=tile,edge=edge)
    close_eaves(b,t,12,8,46,36,26)
    # The roof skirts meet the wall of the next storey; each accessible floor narrows toward the top.
    tiers=((16,11,42,33,29,34),(20,14,38,30,36,40),(23,17,35,27,42,47))
    for index,(x0,z0,x1,z1,y,plate) in enumerate(tiers):
        floor(b,t,x0,z0,x1,z1,y)
        facade(b,t,x0,z0,x1,z1,y,plate)
        for x in (x0+2,x1-2):
            for z in (z0+2,z1-2):
                b.place(x,y+1,z,MC+"bookshelf" if theme=="ashen" else t.timber("planks"))
                b.place(x,y+2,z,M+t.vase,facing="north")
        for x in (x0+1,x1-1):
            beam(b,t,x,z0,x,z1,plate-1)
            b.place(x,plate-2,(z0+z1)//2,MC+"lantern",hanging="true")
        roof(b,t,x0-3,z0-3,x1+3,z1+3,plate+1,style="irimoya" if index==2 else "hip",
             skirt=None if index==2 else 5,color=tile,edge=edge,crest="light_gray")
        close_eaves(b,t,x0,z0,x1,z1,plate)
    for x,z,floor_y,top in ((18,14,14,29),(22,17,29,36),(25,19,36,42)):
        ladder(b,t,x,z,floor_y,top)
        b.fill((x,top+1,z),(x,top+2,z),MC+"air")
    # Projecting gables break up the long straight courses of the first two parapets.
    for x in (18,35):
        roof(b,t,x,32,x+5,38,29,style="gable",axis="z",color=tile,edge=edge)
    roof(b,t,26,29,32,34,37,style="gable",axis="z",color=tile,edge=edge)
    for x in (23,35):
        b.place(x,54,22,MC+"lightning_rod",facing="up")


def bailey(b,t,theme):
    tile,edge,cloth,_=PALETTES[theme]
    # Gate and side wings form an open courtyard in front of the audience hall.
    for x in (4,54):
        for z in range(11,43,5):
            post(b,t,x,z,14,18)
        beam(b,t,x,9,x,44,18)
        roof(b,t,x-2,8,x+2,44,19,axis="z",style="hip",color=tile,edge=edge)
    for x in range(4,56):
        if 24<=x<=34:
            continue
        b.place(x,15,54,MC+"white_terracotta")
        b.place(x,16,54,t.timber("slab"),type="bottom")
    for x in (24,34):
        post(b,t,x,53,14,20)
        b.place(x,15,53,MC+"polished_deepslate")
    beam(b,t,23,53,35,53,20)
    roof(b,t,22,50,36,56,21,color=tile,edge=edge)
    for x in (25,33):
        b.place(x,19,53,MC+"lantern",hanging="true")
    for cx in (7,51):
        floor(b,t,cx-5,41,cx+5,52,14)
        facade(b,t,cx-4,42,cx+4,51,14,20)
        # Side door opens into the central courtyard.
        side=cx+(4 if cx<29 else -4)
        b.fill((side,15,44),(side,18,46),MC+"air")
        roof(b,t,cx-6,40,cx+6,53,21,style="hip",skirt=3,color=tile,edge=edge)
        close_eaves(b,t,cx-4,42,cx+4,51,20)
        floor(b,t,cx-3,44,cx+3,49,23)
        facade(b,t,cx-3,44,cx+3,49,23,27)
        roof(b,t,cx-5,42,cx+5,51,28,color=tile,edge=edge)
        close_eaves(b,t,cx-3,44,cx+3,49,27)
        ladder(b,t,cx-2,46,14,23)
        b.place(cx,24,46,MC+"lectern",facing="south")
        # Recess the chest in a wall-length cabinet, directly against the rear wall.
        floor(b,t,cx-3,50,cx+3,50,15)
        reward_chest(b,(cx,15,50),t.wood,theme+"_wayhouse")
        for xx in (cx-2,cx+2):
            b.place(xx,16,50,M+t.vase,facing="north")
        beam(b,t,cx,42,cx,51,20)
        b.place(cx,19,46,MC+"lantern",hanging="true")
    for x in (17,41):
        for z in (44,50):
            b.place(x,15,z,MC+"polished_deepslate")
            b.place(x,16,z,M+"hanami_lantern",lit="true")
    for cx in (7,51):
        if theme=="moonlit":
            for z in range(19,34):
                for x in range(cx-2,cx+3):
                    border=abs(x-cx)==2 or z in (19,33)
                    b.place(x,14,z,MC+("prismarine_bricks" if border else "water"))
                    if not border:
                        b.place(x,13,z,MC+("sea_lantern" if z in (22,30) else "prismarine"))
            for z in (21,25,32):
                b.place(cx,15,z,MC+"lily_pad")
        elif theme=="ashen":
            for z in (21,26,31):
                beam(b,t,cx-1,z,cx+1,z,15)
                b.fill((cx-1,16,z),(cx+1,17,z),MC+"bookshelf")
                beam(b,t,cx-1,z,cx+1,z,18)
                b.place(cx,19,z,M+"hanami_lantern",lit="true")
        else:
            for z in (22,30):
                for x in (cx-2,cx+2):
                    post(b,t,x,z,15,20)
                beam(b,t,cx-2,z,cx+2,z,20)
                if theme=="vermilion":
                    b.place(cx,19,z,MC+"bell",attachment="ceiling",facing="north")
                else:
                    for x in (cx-1,cx+1):
                        b.place(x,19,z,MC+"chain",axis="y")
                        b.place(x,18,z,M+"silk_palace_lantern",hanging="true")
    # Gold-lit curtains pick out the castle entrance against the midnight sky.
    beam(b,t,23,37,35,37,23)
    for x in (23,24,34,35):
        b.place(x,22,37,M+cloth+"_noren",facing="south")
    roof(b,t,22,35,36,41,24,color=tile,edge=edge)


def build_keeps():
    for theme,t in THEMES_BY_NAME.items():
        b=Blueprint()
        plinth(b,t)
        keep(b,t,theme)
        bailey(b,t,theme)
        approach_stairs(b,t)
        x,y,z=20,15,28
        mob="shrine_maiden" if theme=="lantern" else "veil_sentinel"
        b.entities.append(Compound({
            "pos":List[Double]([x+.5,float(y),z+.5]),"blockPos":List[Int]([x,y,z]),
            "nbt":Compound({"id":String(M+mob),"Rotation":List[Float]([90.,0.]),"PersistenceRequired":Byte(1)}),
        }))
        b.save("interstice/"+theme+"_keep",(59,55,59))
