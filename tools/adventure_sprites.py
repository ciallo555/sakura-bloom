"""Adventure inventory sprites on the same 16-texel grid as the woodland charms."""
from charm_sprites import pixel_sprite

# The shadow, midtone and highlight ramps echo the bell glaze, fish jade and dyed cord.
RAMPS = (
    ("#805c58", "#ae7757", "#dba261", "#f1c480", "#ffe6a1", "#fff6d1"),
    ("#44646e", "#51847e", "#78b5a8", "#9fdbbe", "#cbf1d0", "#fff9df"),
    ("#713c59", "#a34e72", "#d76b82", "#ee94a5", "#ffc3cb", "#fff0dd"),
    ("#594562", "#826485", "#b195b6", "#d6b7d2", "#f4d9e2", "#fff4eb"),
)
TRIM = dict(k="#966a4f", g="#edb969", h="#ffe7a6", r="#d67996", t="#ffced7")

# Compact rows use a dash for an empty scanline. o/s/m/p/l/w run from shadow to glint.
SHARDS = (
    """- - ........mpm ......mpllpm .....mpwwlpmo ....mpwlmlppso
       ...spllpksppso ..smplppsmmmsso ..spppmmkppsmso ..smmpmmspsmso
       ...msmmmmsmso ...ospppmmsso ....osmmssoo .....oosso - -""",
    """- - ..........mppm ........mpplwlm ......mpplppwlo ....mpplpslplso
       ...mplpmslppso ..mllmslplplso .mllpslpllpsso .mppsppwwpmso
       ..mppplppmsso ...smpppmsoo ....smmsso .....soo - -""",
    """- - ............ms ...ms.....spls ...splmmsppwlo
       ...mwlpppllpso ..smllpppppmso ..mppppmmmlpso ..splmssmppmo
       ..smllpplpmso ...smpppmmso ...ssmmmsso ....osmsso .....ooo - -""",
    """- .............ms ...........mpls ..........mpwpo ........mpwlps
       .......mplllso ......mpplmso .....mpplmos ....mpppmlls ....splllmso
       ...splmssso ...mppso ..mpsso ..msoo .so -""",
)
CORES = (
    """- .........ms ........mpo .......mpwo ....m..mllo ....pm.mpplm
       ...mplmppplms ..mpllplppsmpo ..mllpplppmpls ..splppwlplpmo
       ..spppllwllpmo ...smpllplpmo ....smpllpmo .....gmppmk ......kggk -""",
    """- - ......mmm .....mpllpms ...smplwwllpms ...mplwwlplpmo
       ..mplllpplpppso ..mlpppmspllpso ..mpplmmplwwpso ..smppllwlpmmso
       ...smmpppmlpso ...smmmpplpmo ....smmpppso .....gmmmso ......kggk -""",
    """- .............mp ............mlo ...........mplo ..........mpplo
       .........mllpso ........mpplso .......mplpso ......mllplso .....mplmppso
       ....mplpppso ...mpllmmso ..smplpmsso ..mppmgkkso ...sgghgko ....okko""",
    """- - ........mm ......mpplm ....smllwwlpms ...smlwlpwlllmo
       ..smlwplplpplso ..mlpppmplplpso ..splpmpsmplpso ..smllppmspppso
       ...smpppllpmmso ...sommpplpsso ....osmmppsso ......sggmso .......okko -""",
)
CHARMS = (
    """- - .........hg ...hg...gph..gh ...gpg..spl.gph
       ...mllmmrprmpmo ..splllpplllppo ..mllwlppwplpmo
       ..gmplplpmplpmg ..ghhggghhggghk ...kghhhggghhk
       ....kgmmssmkg .....rr..k..r ....rtt....rt .....rs....s -""",
    """.......rr .....rt..r .....r...sr ......rrrs .......gh
       .....gmppmg ....gplwlppk ...smlwwpplms ...mpllpmlppmo
       ...mppmpllpmo ...smppwwpmso ....gmllpmg .....kgggk
       .......gr .......rt ......sr""",
    """- .....ss...ss ...smplm.mplms ..splp.msp.plps
       ..mpm..sps..mps ..splmsmplmspmo ...smplplplmso
       .....sphghpmo ....sppghgpps ...mpmg.m.gmpo
       ...mpo..s..smo ...smo.....sm ...ghg....ghg
       ..rrtr....rtrs ..rsrr....rsrs ..s..s.....s.s""",
    """- .....ggg ....ghhhgk ...gplllpgk ..gplwwllpgk
       ..glwwpplpsk ..gllpplppsk ..gppplllpsk ..kmpppppmsk
       ...kgmppmsg ....kkgggkg ........gghk .........kggk
       ..........kghk ...........kgkr .............rt""",
)
SEAL = """.........ghhg ........gk..hg ........kg..gk .......gkgggk
          .....mppppmkg ....mpwwlpplmo ...mllpmmmppmo ...mplm@@@pmso
          ...mpmm@@@pmso ...sppp@@@pmso ...sgllppmmsoo ...kgghgggkogr
          ....kghhhgk..rt .....kkkkk...rr .............rs -"""
CRESTS = (("gmg","mhm","gmg"), ("mgh","hmm","ghg"), ("hhh","mgm","gmg"), ("mgm","hmh","mgm"))
BLADES = (
    """..............mp .............mlo ............mwlo ...........mwlso
       ..........mllso .........mllso ........mllso .......mllso
       .....gmlpso ....ghgppo .....khgs ......skg .....ghs ....skg ...ghs ..rso""",
    """...............w ..............ml .............mpo ...........mplpo
       .........mplwlso ........mpwlmso .......mpwlmso ......mpwlmso
       ....gmpwlso ...ghgppso ....kghso ......kg .....ghs ....skg ...ghs ..rso""",
    """..............pl ............mplo ...........mpwlo ..........mplps
       ...........mwso .........mpwlo ........mpwlso .......mplpso
       ....ggmplmso ....ghgpps .....sghso ......kg .....ghs ....skg ...ghs ..rso""",
    """..............ml .............mlo ...........mplso ..........mwlso
       ..........mlls ........mplpso .......mwlmso .......mwps
       .....gmplso ....ghgpso .....khgs ......skg .....ghs ....skg ...ghs ..rso""",
)
SLIP = """.........ghg ........gk.g ......mppggs .....mpwwlppso
          .....mwlrrllso .....mpllwlpso ....mwlrrrlpo ....mllwrrlpo
          ....mllrrwlpo ...mpllwrrpo ...mllrrwlpo ...mplwlppso
          ...mrrrllpso ..smpplppso ...smpppso .....ssso"""
FAN = """...........m ..........mp..p ....p..p.mlp.mp ....pm.pllplmpls
         .m..plmplplplpmo .mpmpllpllplpmo ..mpllplplplpmpp
         ..mplplplpmplpso .mmplplplppmpso ..mmppmplpmppso
         ...smppmppppmmo .....smgmpmsoo ......ghksso .....ghk..rt ....gkk..rr ...rso..ss"""
POUCH = """- .....pm..mp ....plpmmplp ....mllpplps .....gghgggghg
           ....mpggk...kg ...mplpppm..rt ...mlplpppm..rs ..mplp@@@lpm
           ..mlpp@@@pppmo ..mppp@@@pmpmo ..smppllplpmmo ...mppplpppms
           ...smmppppmsso ....sgmmmmsso .....okkkko"""
CLOTH = (("tmt","mhm","tmt"), ("mll","lmm","lll"))

def render(rows, family, motif=None, ramp=None):
    colors = dict(zip("osmplw", ramp or RAMPS[family]), **TRIM)
    lines = [line.replace("-", "") for line in rows.split()]
    if motif:
        motif_rows = iter(motif)
        lines = [line.replace("@@@", next(motif_rows)) if "@@@" in line else line for line in lines]
    return pixel_sprite(colors, lines)

def sprite(kind, family):
    if kind == "seal":
        return render(SEAL, family, CRESTS[family])
    designs = {"shard": SHARDS, "core": CORES, "blade": BLADES, "charm": CHARMS}
    return render(designs[kind][family], family)

def talisman():
    return render(SLIP, 0, ramp=("#886773", "#ad8887", "#d4b5a2", "#efd7bc", "#fff0d3", "#fffae6"))

def maple_fan():
    return render(FAN, 2, ramp=("#733d50", "#984653", "#c55a5c", "#ea806e", "#ffc09b", "#ffedc5"))

def pouch(cloud):
    return render(POUCH, 1 if cloud else 2, CLOTH[int(cloud)])
