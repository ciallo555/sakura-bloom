"""Hand-pixelled 16×16 inventory art for the four Interstice districts."""
from charm_sprites import pixel_sprite

# Dye, lacquer and stone ramps run from an inked edge to a single bright glint.
RAMPS = (
    ("#52383c", "#89503a", "#c4773e", "#eda647", "#ffcf70", "#fff1bd"),
    ("#293f50", "#386470", "#478f92", "#73b8af", "#afe1cc", "#e6f6df"),
    ("#492d40", "#77384b", "#af4455", "#df665d", "#f5a47c", "#ffe0ad"),
    ("#302d41", "#4f475f", "#706780", "#998caa", "#c3bacd", "#eee4eb"),
)
TRIM = {
    "k": "#61454a", "b": "#9e704e", "g": "#d5a05a", "h": "#f9d891",
    "r": "#943951", "t": "#e67b88", "a": "#314855", "i": "#e6d8b9",
}


def render(rows, family, ramp=None):
    palette = dict(zip("osmplw", ramp or RAMPS[family]), **TRIM)
    return pixel_sprite(palette, [line.replace("-", "") for line in rows.split()])


# The materials have their own inks. Ivory, aged bronze, charcoal and shell
# accents carry the object's form alongside each district's lacquer colours.
SHARDS = (
    # A torn amber nugget. The coiled wick is visible through the broad cut face.
    (
        {"o": "#4b352e", "s": "#8e4a28", "m": "#bf6225", "p": "#dd862d",
         "l": "#efa941", "y": "#f8ca67", "w": "#ffe7aa", "k": "#392c32", "e": "#8a3b2e"},
        """-
           ....sssmmss
           ...swwlllpms
           ..swyyyllpmms
           ..swyyylleeppms
           .swyyllyeklypms
           .sllplllkkllpps
           ..sllpyykklppps
           ..slllppkklppmo
           ..sylppppkkmmso
           .syllpmmmpkmms
           .slllpppmmmso
           ..smmmppmso
           ....sssso
           -
           -""",
    ),
    # A side view of a tapered sea snail shell, with ivory ribs and an open flared lip.
    (
        {"o": "#293d4b", "s": "#365965", "m": "#508581", "p": "#7bb7a1",
         "l": "#a9d5b6", "i": "#cccdaa", "w": "#fae8bd", "d": "#594e5b", "t": "#9d807e"},
        """-
           -
           -
           .........ssspp
           .......sspplwlo
           .....spplwlpwiso
           ...splwlpwlwitto
           .splwilpwlpwidto
           ..wilmpwlpwiddoo
           ...lmsmlmpwidooo
           .....sssmpwidtoo
           ......smplwitto
           ....sppllswiio
           ....slms...wo
           .....s
           -""",
    ),
    # A single lacquered scale with two lace holes, a ridged crown and an overlapping point.
    (
        {"o": "#442a37", "s": "#723043", "m": "#9e354b", "p": "#c94e4f",
         "l": "#e57763", "h": "#ffb686", "g": "#ceb27b", "w": "#ffe4ab"},
        """-
           ...ssssssoooo
           ..slhhllllllpo
           ..slgoglpgogpo
           ..smgolmpgolso
           ..spppmmmpppmo
           ..slhhllpppmmo
           ..slpppppmmmmo
           ..spppppmmmms
           ...ppppmmlpso
           ...slppmlpso
           ....slllpsso
           .....slpsso
           ......spso
           .......oo
           -""",
    ),
    # A ragged flight feather. Thin air breaks separate its barbs from the pale central quill.
    (
        {"o": "#34344a", "s": "#53516c", "m": "#79798e", "p": "#9ea2ad",
         "l": "#bed0cd", "w": "#ede7d7", "d": "#515d70"},
        """-
           ..........ssss
           ........smpplwo
           ......msppllwpo
           .....splpmlwppo
           .......pmlwlpso
           ....smpplwlps
           ...smppswlpps
           ..sppsswlpmmms
           ....spwlps
           ..spmwlppmmso
           ..smslpmmso
           ...wlmso
           ..lp
           .lws
           .s""",
    ),
)

CORES = (
    # A clay oil lamp in profile: the wick burns at the spout and a curled handle rises on the right.
    (
        {"o": "#493337", "s": "#7f4037", "m": "#a75438", "p": "#e17e3d",
         "l": "#efa951", "h": "#ffd374", "w": "#fff4bd", "k": "#45333b", "i": "#ebae75", "b": "#bd7152"},
        """-
           ....p
           ...pl
           ..pllp
           ..plhlp....ss
           .plhwhp...sbis
           ..phwlp...s..s
           ...ppk....msps
           .iiiikbbiiipms
           ..piiipbbbipps
           ...sppmmmmpps
           ....sbbmmmms
           .....sbbbss
           ......sss
           .....sbbbs
           -""",
    ),
    # An ivory pearl nested in the turquoise flutes of an open scallop.
    (
        {"o": "#293e50", "s": "#3d646a", "m": "#559889", "p": "#84bca4",
         "l": "#c1d6ab", "h": "#d7ba9a", "k": "#9e8791", "i": "#e2d1ba", "w": "#fff3d4", "x": "#aa9fa5"},
        """-
           .....pss.ps
           ...ppplssplps
           ..spmllpplpmpps
           .spmlplpmlpmlpo
           .lpmplpmmlpmpso
           .mpmplmhhhmppso
           .spmpmiwwihmso
           ..smmhwwiihkso
           ...sshiihhxko
           ..pplhihhxkkpl
           ..mlpmmxkkmpmo
           ...sppplllppo
           ....smmpppso
           ......ssso
           -""",
    ),
    # A hooked oni horn, with a hollow ivory fracture across its severed base.
    (
        {"o": "#482f3e", "s": "#713747", "m": "#9a444d", "p": "#c15a50",
         "l": "#d68263", "h": "#f2bd85", "w": "#ffdc9f", "k": "#704546"},
        """-
           ..........ssss
           .......ssplllmo
           ......spllmms..o
           .....splmss
           ....spps
           ....spmso
           ....slpmo
           ....slpmso
           ...spllpmso
           ..sllplmmsso
           ..swwhllmmsso
           ..hwhhwwhhmso
           ..whkkkhwhso
           ...hhkkhho
           ....hhhh""",
    ),
    # A broken bronze mirror: a partial circular rim surrounds a face cracked through its patina.
    (
        {"o": "#393443", "k": "#5e4c4c", "b": "#997456", "g": "#d1a268",
         "h": "#fae1a4", "d": "#425068", "s": "#59637a", "m": "#778398", "p": "#97a9b6", "l": "#bfd5d2", "w": "#edead8"},
        """-
           .....bbgggg
           ...bghhhghhg
           ..bghplllmp
           ..ghplllpmd
           .bhpllplmsd..m
           .bglwplmsdmmd
           .bhplpmsdmpd
           .bglpmsdppd..g
           .bbpppdmddd.bb
           ..bgmmdmssmgb
           ..bggsdmspgb
           ...bggddmgb
           ....bbgggb
           ......bbb
           -""",
    ),
)

# The stamp silhouettes also identify their district: lantern, boat, bridge and mirror.
SEALS = (
    """-
       ......ggg
       .....gb.bg
       .....gb.bg
       ....bghhhgb
       ...kgggggggk
       ....mllplms
       ....plrwrls
       ....plrwrls
       ....mplplms
       ....kgghggk
       .....bbgbb
       .......r
       ......trt
       ......r.r
       -""",
    """-
       ........ps
       .......lps
       ......lwps
       .....llpps
       ....llppms
       ....ppmmms
       ......gb
       ..ggg.gh....gh
       ..bghhghhhhggo
       ...bmmpplpmmo
       ....osmmmmso
       ........gk
       ........rt
       .........r
       -""",
    """-
       .....ghghg
       .....gb.gb
       .....kggbk
       ...g..rs..g
       ..ghghhhhghg
       ..ggggbbgggb
       ...ppppppmm
       ...pgggggmm
       ...pgmmmgms
       ...pgo.omgsk
       ..bpg...gmsb
       ..kkk...kkkb
       ...........rt
       ............r
       -""",
    """-
       ......ggg
       .....gh.hg
       ......ggb
       .....ghhhg
       ....gpllpmb
       ...gllpsmpmb
       ..gllpssmpmmb
       ..bppsmmlpmmb
       ...bmsmplpmb
       ....bsmmpmb
       .....bgggb
       .......g
       ......trt
       ......r.r
       -""",
)

# Each blade has its own spine, guard and grip. All four use the normal handheld transform.
BLADES = (
    # Wickflare: a notched flame with two tongues and a crossguard like an oil lamp.
    """..............p
       .............lp
       ........m...pwps
       ........pm.mwlps
       ........lpmpwlms
       .......mlppwlms
       .......pllwlpso
       ......mlwllpso
       .....mlwlpms
       ..hb.mlpmso
       ..bghgmso..g
       ....kghhgggb
       ....trkkbb
       ...rtk
       ..rtk
       .gbk""",
    # Tidepart: open crescent edge, deep concave throat and a hooked pole grip.
    """............mlll
       ..........mlwwpm
       ........mplppso
       .......mlpms
       ......mlpms
       ......lpps
       .....mlpps
       .....mpmppms
       .....smmlppms
       ......sgssspo
       .....ghb..so
       ....bgk
       ...bga
       ..bka
       .bgg
       .kk""",
    # Crimson Crossing: heavy square-backed cleaver with a brass eye in its spine.
    """..............oo
       ............sppo
       ..........sppplm
       ........sppmmmlo
       .......splgkmplo
       ......smpkgmpplo
       ......smpppmplmo
       .....smppmmplmo
       .....smmsmplmo
       ....gsssmplmo
       ....hgssmmo
       .....hgbso
       ....rtkg
       ...rtk
       ..rtk
       .ggo""",
    # Gloamfeather: three barbs fold back off the blade, leaving air between the vanes.
    """..............wl
       .............lps
       ............lpms
       ...........lpms
       ..........lpms.l
       .........lpmsspm
       ........lpmslpm
       .......lpmsspm
       .....l.lpms..s
       .....lpmmsslp
       ......lpmsps
       .......ghss
       ......hgb.l
       .....pak
       ....sgb
       ...ggo""",
)

CHARMS = (
    # A crown with three candle-like blossoms and an open circlet.
    """-
       .......pp
       ...lp..pl..pl
       ...lp.lwl..pl
       ..pppmplpmpplp
       ...mmpmhmmpmmo
       ...gggggggggg
       ..ghhggbggghhg
       ..ggb......bgb
       ..bgg......gbo
       ...bghgggggbk
       ....bgggggbk
       ....rt...rt
       ....tr....r
       -
       -""",
    # A braided jade lanyard with a pearl set between two dark metal caps.
    """......sss
       .....ml.ss
       .....mp..s
       .....sp.ss
       ......sps
       .......g
       .....bghgb
       .....mlpps
       ....mlwwlps
       ....plwllpm
       ....mplppms
       .....mppms
       .....bgggb
       .......g
       .......rt
       ........r""",
    # A square knot woven from two ribbons. Four open loops surround the crossing.
    """-
       ....mm...mm
       ...lppmsmpplm
       ..mp..pmmp..ps
       ..lp..spps..ps
       ...pplmphmmpps
       ....smphhmms
       ....plgghpms
       ...pssppsmpp
       ...p..ps..sp
       ..mp..ps...pm
       ..ps..s....ps
       .ghg......ghg
       .ptr......ptr
       .r.r......r.r
       -""",
    # A polished hand mirror with a dark reflected moon and an angled carved handle.
    """-
       ....ggggg
       ...ghhhggb
       ..ghwllppgb
       .ghwlllpmmgb
       .glpppmsssgb
       .gpppmslssgb
       .gppmslppsgb
       .bgmssppmsgk
       ..bgmmppsgk
       ...bgggggb
       .....bbkgb
       ........hgb
       .........hgb
       ..........gkb
       ...........kk""",
)

SLIP = """.........kk
          ........ghhb
          ........g.bg
          .....kkkggb
          ....bhiihgk
          ....giiriigk
          ....girrrigk
          ...bhiiriigk
          ...giirrigk
          ...giririgk
          ..bhiirrigk
          ..giiriigk
          ..giiiiigk
          ..ggggggbk
          ...kbbbk
          -"""

FAN = """........p
         .......pls
         ...p...plms...l
         ...pl..pplm..lp
         ...plmsmppmlpms
         p..mplpppllpms
         plm.smppwllpms
         .plpmmppplpppllp
         ..mpplppmppplms
         ...smplmsplmso
         .mmplppmsmmss
         ..smmssgmss
         ......hgb
         .....hgb.tr
         ....ggb...tr
         ...kbk....r"""

POUCHES = (
    # Plum-dyed knot bag with a blossom stitched through the broad front fold.
    """-
       ....pm..mp
       ....lpsmpls
       .....mpmps
       ....ggghgggg
       ....kkggk..rg
       ...mpplppms.rt
       ..mplpppmps..r
       ..plppthtpps
       ..ppmtthttps
       ..pmppthtpps
       ..mpppmppsms
       ..smppmppmms
       ...smmppmmso
       ....osmmso
       -""",
    # The larger brocade purse has a clasp, stepped shoulders and a woven cloud.
    """-
       .....gggggg
       ....gb....gb
       ....g.....bg
       ...ghhhggghhg
       ...bbbbbbbbbkrt
       ..smlpppppmmso.r
       ..mlpppplppmmo
       .smlpplwmpppmmo
       .mlpplwmpmllpmo
       .mppplllmlmmppo
       .mppmppplllppmo
       .smmpppppppmmso
       ..smmppppmmmsso
       ...oggggggggo
       -""",
)


def sprite(kind, family):
    if kind in ("shard", "core"):
        palette, rows = (SHARDS if kind == "shard" else CORES)[family]
        return pixel_sprite(palette, [line.replace("-", "") for line in rows.split()])
    designs = {"seal": SEALS, "blade": BLADES, "charm": CHARMS}
    return render(designs[kind][family], family)


def talisman():
    return render(SLIP, 0)


def maple_fan():
    return render(FAN, 2)


def pouch(cloud):
    return render(POUCHES[cloud], 1 if cloud else 2)
