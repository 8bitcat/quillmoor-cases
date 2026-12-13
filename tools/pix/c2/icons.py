# -*- coding: utf-8 -*-
"""Ikoner 16×16 -> assets/ui/<id>.png. Ritas högst 14×14, konturen läggs på automatiskt.
Familjen: ljust pergament (p) och guld (g) med mörk kontur, enstaka rött/teal/blått som signal."""
from PIL import Image
from px import *

ICONS = {}

ICONS['scene'] = """
...pppppp...
..pppppppp..
.ppYLppLGpp.
.pYLGppGGGp.
.pLGGppGGOp.
.pGGGppGOOp.
.pppppppppp.
.pYLGppGGGp.
.pLGGppGGOp.
.pGGGppGOOp.
.pGGOppOOOp.
.pppppppppp.
pppppppppppp
pppppppppppp
"""

ICONS['suspects'] = """
.....pppp.....
....pppppp....
.qq.pppppp.qq.
qqqq.pppp.qqqq
.qq........qq.
.....pppp.....
.qq.pppppp.qq.
qqqDppppppDqqq
qqDppppppppDqq
qqDppppppppDqq
qqDppppppppDqq
"""

ICONS['board'] = """
gggggggggggggg
gJJJJJJJJJJJJg
gJWWWWJJJJEJJg
gJPPPPRJJWWWJg
gJPPPPJRJPPPJg
gJJJJJJJRPPPJg
gJJEJJJRJJJJJg
gJWWWRRJJJJJJg
gJPPPJJJJWWWJg
gJPPPJJJJPPPJg
gJJJJJJJJJJJJg
gggggggggggggg
"""

ICONS['accuse'] = """
....ppp.......
...ppppp......
gg.pppppppppp.
ggpppppppppppp
ggpppppppppppp
ggpppppppQ....
ggppppppSpp...
ggppppppppp...
ggppppppSpp...
ggpppppppp....
gg.ppppppp....
"""

ICONS['map'] = """
.ppp......ppp.
pppppp..pppppp
ppppSppppSpppp
ppppSppppSRpRp
ppppSpppUSpRpp
ppppSpUUpSRpRp
ppppSUpppSpppp
ppUUSppppSpppp
pUppSppppSpppp
ppppSppppSpppp
ppppSppppSpppp
pppp.pppp.pppp
......pp......
"""

ICONS['office'] = """
......gg......
.....gggg.....
....gggggg....
...gggggggg...
..gggggggggg..
.gggggggggggg.
gggggggggggggg
.pppppppppppp.
.ppYLppp666pp.
.ppLGppp666pp.
.ppppppp666pp.
.ppppppp6G6pp.
.ppppppp666pp.
.ppppppp666pp.
"""

ICONS['shop'] = """
.rpprrpprrppr.
rrpprrpprrpprr
rrpprrpprrpprr
rrpprrpprrpprr
.qNNNNNNNNNNq.
.qNNNLGNNNNNq.
.qNNNGONNNNNq.
.qNNNNNNNNNNq.
pppppppppppppp
pSSSSSSSSSSSSp
pSSSSSGGSSSSSp
pSSSSSSSSSSSSp
pppppppppppppp
"""

ICONS['gift'] = """
..gg......gg..
.gggg.gg.gggg.
.gg.gggggg.gg.
..gggggggggg..
ppppppggpppppp
ppppppggpppppp
ppppppggpppppp
.QQQQQOOQQQQQ.
.pppppggppppp.
.pppppggppppp.
.pppppggppppp.
.pppppggppppp.
.pppppggppppp.
"""

ICONS['friends'] = """
...ppp...qqq..
..ppppp.qqqqq.
..ppppp.qqqqq.
..ppppp.qqqqq.
...ppp...qqq..
..............
..ppppp.Dqqqq.
.pppppppDqqqqq
pppppppppDqqqq
pppppppppDqqqq
pppppppppDqqqq
"""

ICONS['settings'] = """
.....pppp.....
..pp.pppp.pp..
.pppppppppppp.
.pppppppppppp.
..ppppDDpppp..
pppppDDDDppppp
ppppDDDDDDpppp
ppppDDDDDDpppp
pppppDDDDppppp
..ppppDDpppp..
.pppppppppppp.
.pppppppppppp.
..pp.pppp.pp..
.....pppp.....
"""

ICONS['back'] = """
.....pp.......
....ppp.......
...pppp.......
..pppppppppppp
.ppppppppppppp
pppppppppppppp
.ppppppppppppp
..pppppppppppp
...pppp.......
....ppp.......
.....pp.......
"""

ICONS['close'] = """
ppp......ppp
pppp....pppp
.pppp..pppp.
..pppppppp..
...pppppp...
...pppppp...
..pppppppp..
.pppp..pppp.
pppp....pppp
ppp......ppp
"""

ICONS['cross'] = ICONS['close'].replace('p', 'r')

ICONS['check'] = """
...........ttt
..........tttt
.........tttt.
........tttt..
.tt....tttt...
tttt..tttt....
ttttttttt.....
.ttttttt......
..ttttt.......
...ttt........
"""

ICONS['lupp'] = """
...pppp.......
.pppppppp.....
.ppHHCCpp.....
ppHWCCCCpp....
ppHCCCCCpp....
ppCCCCCIpp....
ppCCCCIIpp....
.ppCCIIpp.....
.ppppppppg....
...ppppgggg...
........gggg..
.........gggg.
..........gggg
...........gg.
"""

ICONS['lock'] = """
....pppp....
...pppppp...
..ppp..ppp..
..pp....pp..
..pp....pp..
.gggggggggg.
gggggggggggg
gggggDDggggg
gggggDDggggg
ggggggDggggg
gggggggggggg
.gggggggggg.
"""

ICONS['star'] = """
......gg......
......gg......
.....gggg.....
.....gggg.....
gggggggggggggg
.gggggggggggg.
..gggggggggg..
...gggggggg...
...gggggggg...
..gggggggggg..
..gggg..gggg..
.ggg......ggg.
.gg........gg.
"""

ICONS['flame'] = """
.....o......
.....oo.....
....ooo.....
....oooo..o.
...ooGooo.o.
..ooGGGoooo.
.oooGGGGooo.
.ooGGYYGGoo.
.ooGGYYYGoo.
.ooGYYYYGoo.
..oGGYYGGo..
...ooGGoo...
"""

ICONS['freeze'] = """
......W......
....H.W.H....
.....HWH.....
.H....W....H.
..H.H.W.H.H..
...HHHWHHH...
WWWWWWWWWWWWW
...HHHWHHH...
..H.H.W.H.H..
.H....W....H.
.....HWH.....
....H.W.H....
......W......
"""

ICONS['share'] = """
.....pp.....
....pppp....
...pppppp...
..pp.pp.pp..
.....pp.....
.....pp.....
ppp..pp..ppp
pp...pp...pp
pp...pp...pp
pp........pp
pp........pp
pppppppppppp
pppppppppppp
"""

SPEAKER = """
.....pp.......
....ppp.......
...pppp.......
ppppppp.......
ppppppp.......
ppppppp.......
ppppppp.......
ppppppp.......
...pppp.......
....ppp.......
.....pp.......
"""
ICONS['sound'] = """
.....pp.......
....ppp....g..
...pppp.....g.
ppppppp..g..g.
ppppppp...g..g
ppppppp...g..g
ppppppp...g..g
ppppppp..g..g.
...pppp.....g.
....ppp....g..
.....pp.......
"""
ICONS['sound_off'] = SPEAKER

ICONS['music'] = """
....pppppppp
....pppppppp
....pp....pp
....pp....pp
....pp....pp
....pp....pp
....pp....pp
..pppp..pppp
.ppppp.ppppp
.ppppp.ppppp
..ppp...ppp.
"""
ICONS['music_off'] = ICONS['music']

ICONS['bell'] = """
.....gg.....
....gggg....
...gggggg...
..gggggggg..
..gggggggg..
..gggggggg..
..gggggggg..
.gggggggggg.
.gggggggggg.
gggggggggggg
gggggggggggg
....pppp....
.....pp.....
"""
ICONS['bell_off'] = ICONS['bell']

ICONS['pin'] = """
....rrrr....
...rrrrrr...
...rrrrrr...
....rrrr....
....rrrr....
...rrrrrr...
..rrrrrrrr..
..rrrrrrrr..
.....FM.....
.....FM.....
.....FM.....
.....FM.....
......M.....
"""

ICONS['thread_knot'] = """
.rrr......rrr.
rr.rr....rr.rr
r...rr..rr...r
r....rrrr....r
rr...rrrr...rr
.rrrrrrrrrrrr.
.....rrrr.....
....rr..rr....
...rr....rr...
..rr......rr..
..r........r..
"""

ICONS['door'] = """
...pppppp...
..pppppppp..
.pp111111pp.
.p11111111p.
.p1JJ11JJ1p.
.p1JJ11JJ1p.
.p11111111p.
.p11111YG1p.
.p11111111p.
.p1JJ11JJ1p.
.p1JJ11JJ1p.
.p11111111p.
pppppppppppp
"""

ICONS['calendar'] = """
..g......g..
rrgrrrrrrgrr
rrrrrrrrrrrr
rrrrrrrrrrrr
pppppppppppp
ppQQpQQpQQpp
pppppppppppp
ppQQpGGpQQpp
pppppppppppp
ppQQpQQppppp
pppppppppppp
"""

ICONS['archive'] = """
pppppppppppppp
pppppppppppppp
pppppppppppppp
.QQQQQQQQQQQQ.
.pppppppppppp.
.pppDDDDDDppp.
.pppppppppppp.
.pppppppppppp.
.pppppppppppp.
.pppppppppppp.
.pppppppppppp.
"""

ICONS['folder'] = """
.ppppp........
ppppppp.......
pppppppppppppp
pppppppppppppp
gggggggggggggg
gggggggggggggg
gggggggggggggg
gggggggggggggg
gggggggggggggg
gggggggggggggg
gggggggggggggg
"""

ICONS['trophy'] = """
..gggggggggg..
gggggggggggggg
g.gggggggggg.g
g.gggggggggg.g
.g.gggggggg.g.
..gggggggggg..
....gggggg....
.....gggg.....
......gg......
......gg......
....gggggg....
...gggggggg...
...gggggggg...
"""

ICONS['rate'] = """
.pppppppppppp.
pppppppppppppp
ppppppRRpppppp
ppppppRRpppppp
pppRRRRRRRRppp
ppppRRRRRRpppp
pppppRRRRppppp
ppppRRppRRpppp
pppppppppppppp
.pppppppppppp.
...ppp........
..pp..........
"""

ICONS['more'] = """
.pp...pp...pp.
pppp.pppp.pppp
pppp.pppp.pppp
.pp...pp...pp.
"""

ICONS['restore'] = """
pp...ppppp....
pp.ppppppppp..
ppppp....pppp.
pppp.......ppp
ppppp......ppp
pppppp......pp
............pp
pp..........pp
ppp........ppp
.ppp......ppp.
..pppppppppp..
....pppppp....
"""

ICONS['language'] = """
....ppppp....
..ppQpQpQpp..
.ppQppQppQpp.
.pQpppQpppQp.
pQQQQQQQQQQQp
ppQpppQpppQpp
ppQpppQpppQpp
ppQpppQpppQpp
pQQQQQQQQQQQp
.pQpppQpppQp.
.ppQppQppQpp.
..ppQpQpQpp..
....ppppp....
"""

ICONS['info'] = """
....pppp....
..pppppppp..
.ppppDDpppp.
.ppppDDpppp.
pppppppppppp
ppppDDDppppp
pppppDDppppp
pppppDDppppp
.ppppDDpppp.
.pppDDDDppp.
..pppppppp..
....pppp....
"""

ICONS['play'] = """
gg
gggg
gggggg
gggggggg
gggggggggg
ggggggggggg
ggggggggggg
gggggggggg
gggggggg
gggggg
gggg
gg
"""

ICONS['quill'] = """
.........pppp.
.......ppppppp
......pppppUpp
.....pppppUppp
....pppppUppp.
....ppppUpppp.
...ppppUpppp..
...pppUpppp...
...ppUppp.....
...pUpp.......
...g..........
..gg..........
.gg...........
g.............
"""

ORDER = ('scene suspects board accuse map office shop gift friends settings back close lupp lock star '
         'star_empty flame freeze check cross share sound sound_off music music_off bell bell_off pin '
         'thread_knot door calendar archive folder trophy rate more restore language info play quill').split()


def slash(im):
    """Rött snedstreck med mörk kant (av-läge)."""
    p = im.load()
    red, lite = FLAT['R'], FLAT['E']
    for i in range(1, 15):
        x, y = i, 15 - i
        for dx, dy in ((0, -1), (-1, 0), (1, 1), (2, 0), (0, 2), (-1, 1), (1, -1), (2, 1), (1, 2)):
            xx, yy = x + dx, y + dy
            if 0 <= xx < 16 and 0 <= yy < 16:
                p[xx, yy] = OUT
    for i in range(1, 15):
        x, y = i, 15 - i
        p[x, y] = lite
        if x + 1 < 16 and y + 1 < 16:
            p[x + 1, y + 1] = red
        if x + 1 < 15:
            p[x + 1, y] = red
    return im


def star_empty():
    g = grid(ICONS['star'])
    h, w = len(g), len(g[0])
    rows = []
    for y in range(h):
        r = ''
        for x in range(w):
            if g[y][x] == '.':
                r += '.'
                continue
            inner = all(0 <= x + dx < w and 0 <= y + dy < h and g[y + dy][x + dx] != '.'
                        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            r += '6' if inner else 'Q'
        rows.append(r)
    return icon16(rows)


def build():
    out = {}
    for name in ORDER:
        if name == 'star_empty':
            im = star_empty()
        else:
            im = icon16(ICONS[name])
            if name.endswith('_off'):
                im = slash(im)
        out[name] = im
        save(im, UI, name + '.png')
    return out


if __name__ == '__main__':
    ims = build()
    save(sheet([ims[n] for n in ORDER], scale=8, cols=9), PREVIEW, 'c2_icons.png')
    # även i verklig storlek ×2 och ×1 för läsbarhetskoll
    save(sheet([ims[n] for n in ORDER], scale=2, cols=14, gap=3), PREVIEW, 'c2_icons_small.png')
    print('ikoner:', len(ims))
