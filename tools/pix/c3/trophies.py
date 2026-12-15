# -*- coding: utf-8 -*-
"""C3: trofeer 16x16 -> assets/items/trophy_19..26.png. Samma motor som C2 (gemener fasas, versaler ar fasta)."""
from common import px

FIRST = 19
T = []  # (teckenkarta, engelsk beskrivning)

T.append(("""
.....gg.....
....gggg....
.gggggggggg.
.g...gg...g.
g.g..gg..g.g
g.g..gg..g.g
gggg.gg.gggg
.gg..gg..gg.
.....gg.....
.....gg.....
...nnnnnn...
..nnnnnnnn..
""", "Small brass scales on a wooden base"))

T.append(("""
...gggggg...
..gYYYYYYg..
..gggggggg..
...ggggYg...
..gggggYYgg.
.ggLggggYggg
.gLgggggYggg
.gLggggggggg
.ggggggggggg
..ggggggggg.
...ggggggg..
..nnnnnnnn..
""", "Golden honey pot, honey running over the rim"))

T.append(("""
nnnnnnnnnnnn
.7...nn...7.
.7...EE...7.
.7..ERRV..7.
.7..PPPS..7.
.7..PDPD..7.
.P..PPPS..P.
.STtttttTtS.
....tLtt....
....tttt....
....CCCI....
....C..I....
...22..22...
""", "Little marionette hanging from its wooden cross"))

T.append(("""
.VVVV.rrrrrrr.
VPPPPVrLrrrLrG
VPVVVPrLrLrLr.
VPVPVPrLLLLLrG
VPVPPPrLLLLLr.
VPVVVVrLrLrLrG
VPPPPVrLrrrLr.
.VVVV.rrrrrrrG
""", "Rolled patterned carpet with a gold tassel fringe"))

T.append(("""
..JJJJJJ..
..1JJJJ2..
.HHHHHHHH.
HWGGEEEEEC
HWGEEEEERC
HEPPPPPPRC
HEPPRRPPRC
HEPPPPPPRC
HEEEEERRRC
HEEERRRRVC
.CCCCCCCC.
""", "Corked jar of red and golden spice"))

T.append(("""
...bbbbbb...
..bbbbbbbb..
.bbWWbbbbbb.
.bWWbbbb9bb.
bbWbbbb99bbb
bbbbbb99b9bb
bbbbb99bbbbb
.bbbbbbbbWb.
.bbbbbbbbbb.
..bbbbbbbb..
..gggggggg..
....gggg....
...gggggg...
""", "Crystal ball on a brass foot"))

T.append(("""
.tttttttttt.
.tZZZZZZZZt.
.tZZZZZZZZt.
..YG.YLG.LG.
.YLGYLGGYLGO
tttttttttttt
ttttYLGttttt
tttttGOttttt
tttttttttttt
tttttttttttt
""", "Small tin cash box, open and full of coins"))

T.append(("""
.....gg.....
....gggg....
....gggg....
...ERRRRV...
.YYYYERVYYY.
gggggERgVggg
ggggggRggVgg
ggggggEgggVg
gggggggggggg
OOOOOOOOOOOO
gggggggggggg
.gggggggggg.
""", "Gold weight with a red ribbon"))


def build():
    out = []
    for n, (rows, desc) in enumerate(T, FIRST):
        im = px.icon16(rows, valign='bottom', dy=0)
        px.save(im, px.ITEMS, 'trophy_%d.png' % n)
        out.append(im)
    return out
