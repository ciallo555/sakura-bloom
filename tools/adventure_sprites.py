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


SHARDS = (
    # A jagged chunk of amber with a carbonised wick trapped in the middle.
    """-
       ........mmm
       ......mpllls
       .....mplpwlpmo
       ....mpplwwpppo
       ...mplllpppmms
       ...plllppkmmmo
       ..mplpppkbppmmo
       ..plpppkkpppmmo
       ..mppppkpppmms
       ...mpppmppmmo
       ...omppppmmo
       .....ommmso
       ......osso
       -
       -""",
    # The flared lip, spiral and chipped lower edge belong to the same shell.
    """-
       .........ss
       .......smpls
       .....smplwwps
       ....smplppplmo
       ...smlpsssmplms
       ..smlpslpmsmlmo
       ..mplslllmsplmo
       ..splsmmsmplpso
       ...sppppmplpso
       ....smplllpso
       .....mlpmso
       ....mllso
       ....mms
       -
       -""",
    # Overlapping lacquer scales still tied together by two rivets.
    """-
       .........sssss
       .......smppppmo
       ......smplppmmo
       ......mwppmmgso
       ...sssmppmmmsso
       ..smllpmmsssso
       ..mlppmsso...o
       ..mpppmsssso
       ..sgpmsmlppso
       ...smmsmlpmmo
       ....sssmpmmso
       .......smmsso
       ........ssoo
       -
       -""",
    # A chipped crystal feather, with a dark shaft between two planar facets.
    """-
       ...........sss
       ..........sllpo
       .........swllmo
       ........sllpmso
       .......sllppso
       ......sllm.mso
       .....sllpmss
       .....mppssmo
       ....slmmmmo
       ....ppmsso
       ...smsoo
       ...mso
       ..sso
       ..s
       -""",
)

CORES = (
    # A live flame around a wick, held in a small bronze oil cup.
    """.........m
       ........mp
       .......mpls
       .......plls
       ....m.mplpm
       ....mpmplpms
       ...mplllpmmls
       ...pllwllpplso
       ...mplwwlllpso
       ....mplwkppmo
       .....mppksso
       ...gghhhgggb
       ....bggggbk
       .....bggbk
       ....bbggbbk
       -""",
    # A cool, round pearl in a broken dark-turquoise oyster cup.
    """-
       .......sssss
       .....smlllppso
       ....smwwlllpmso
       ....mlwwllppmso
       ...smlllppppmmso
       ...smlpppppmmmso
       ...smmppppmmmso
       ..p.smmppmmms.ls
       ..lp.ssmmmss.pls
       ..mplppsssssllmo
       ...mllllpplllmo
       ....smmplllmso
       .....osmmmmso
       .......osso
       -""",
    # The growing horn has a banded root and a much darker inner curve.
    """-
       .............so
       ............lso
       ...........lps
       ..........ppms
       .........lpmso
       ........lpmsso
       .......lpmss
       ......lppms
       .....lpmmsso
       ....lppmmso
       ...lppmsso
       ..bghhmms
       ..kgghhgs
       ...kgggk
       ....kkk""",
    # Two fractured planes of dark glass, with a stepped gap at the break.
    """-
       .........l
       .......llp
       .....llwpm...p
       ...llwlpm..pps
       ..lwllpm..mpps
       ..plpmm..mppso
       ..pmmmo.mppmso
       ..mmso.mppmsso
       ..mso.mppmsso
       ..so.mppmsso
       ....mpmmsso
       ...spmsso
       ...smso
       ...so
       -""",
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
    designs = {"shard": SHARDS, "core": CORES, "seal": SEALS, "blade": BLADES, "charm": CHARMS}
    return render(designs[kind][family], family)


def talisman():
    return render(SLIP, 0)


def maple_fan():
    return render(FAN, 2)


def pouch(cloud):
    return render(POUCHES[cloud], 1 if cloud else 2)
