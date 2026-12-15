# -*- coding: utf-8 -*-
"""C3: ikoner 16x16 -> assets/ui/<id>.png. Samma familj som C2: ljust pergament (p) och guld (g) med mork kontur,
enstaka rott/teal som signal. Ritas hogst 14x14, konturen laggs pa automatiskt."""
from common import px

ICONS = {}
ORDER = 'collection mission new coat podium medal event tent'.split()

# vitrinskap med krona och fotter, sma skatter pa hyllorna
ICONS['collection'] = """
....gggggg....
.pppppppppppp.
pppppppppppppp
pNNNNNppNNNNNp
pNNGNNppNEENNp
pNGGGNppNRRNNp
pSSSSSppSSSSSp
pNNNNNppNNNNNp
pNTTNNppNNLNNp
pNTTTNppNGGGNp
pSSSSSppSSSSSp
pppppppppppppp
pppppppppppppp
pp..........pp
"""

# pergamentrulle med bock
ICONS['mission'] = """
.pppppppppppp.
pSpppppppppppp
.pppppppppppp.
..pppppppppp..
..ppppppppZp..
..pppppppZZp..
..pZppppZZpp..
..pZZppZZppp..
..ppZZZZpppp..
..pppZZppppp..
..pppppppppp..
.pppppppppppp.
ppppppppppppSp
.pppppppppppp.
"""

# rod stjarnsmall med guldstjarna (ingen text)
ICONS['new'] = """
......rr......
.rr..rrrr..rr.
.rrrrrrrrrrrr.
..rrrrYLrrrr..
..rrrrYLrrrr..
.rrYYYYLLGGrr.
rrrrYLLLGGrrrr
rrrrrLLGGrrrrr
.rrrrLLGGrrrr.
..rrYLrrGGrr..
..rrYrrrrGrr..
.rrrrrrrrrrrr.
.rr..rrrr..rr.
......rr......
"""

# rock pa galge
ICONS['coat'] = """
......gg......
.....g..g.....
......gg......
....pTppTp....
..pppTppTppp..
.ppppTTTTpppp.
ppppppTTpppppp
ppp.ppppGp.ppp
ppp.pppppp.ppp
ppp.ppppGp.ppp
ppp.pppppp.ppp
....ppppGp....
...pppppppp...
...pppppppp...
"""

# prispall med stjarna
ICONS['podium'] = """
......LG......
....LLLGGG....
.....LLGG.....
....LL..GG....
..............
....gggggg....
....gggggg....
....gggggg....
ppppgggggg....
ppppgggggg....
ppppggggggqqqq
ppppggggggqqqq
ppppggggggqqqq
ppppggggggqqqq
"""

# medalj med band
ICONS['medal'] = """
.rrr......rrr.
.rPrr....rrPr.
..rPrr..rrPr..
...rPrrrrPr...
....rPrrPr....
.....gggg.....
....gggggg....
...gggggggg...
..gggYLLgggg..
..ggYLLLGggg..
..ggLLLGGggg..
..gggLGGOggg..
...gggggggg...
....gggggg....
"""

# vimpelrad i tva vaningar
ICONS['event'] = """
pp..........pp
rrpp......ppgg
rrrrpppppprggg
rrrr.gggg.gggg
.rr..gggg..gg.
.rr...gg...gg.
......gg......
pp..........pp
ttpp......pprr
ttttpppppprrrr
tttt.pppp.rrrr
.tt..pppp..rr.
.tt...pp...rr.
......pp......
"""

# randigt marknadstalt med vimpel
ICONS['tent'] = """
......GG......
......G.......
......pp......
.....rppr.....
....rrpprr....
...prrpprrp...
..pprrpprrpp..
.rpprrpprrppr.
rrpprrpprrpprr
VVSSVVSSVVSSVV
.ppppNNNNpppp.
.ppppNNGNpppp.
.ppppNNNNpppp.
.ppppNNNNpppp.
"""


def build():
    out = {}
    for name in ORDER:
        im = px.icon16(ICONS[name])
        out[name] = im
        px.save(im, px.UI, name + '.png')
    return out
