# -*- coding: utf-8 -*-
"""Portratt 1.1 (Marknaden): tilda, oskar, mirabel, bram. Bygger pa motorn i ../b."""
import math
from eng import *
from face import *

HI_RED = hx('f7ab6c')
HI_BLOND = P['g0']
DARKM = hx('4a1f2a')


def curl(c, x, y, r, ramp, hi, lo):
    c.fill(ell(x, y, r, r), ramp, lit=1, sh=1)
    c.px(int(x) - 1, int(y) - 1, hi)
    c.px(int(x) + 1, int(y) + 1, lo)


# ------------------------------------------------------------------ tilda
def tilda(ex):
    c = Cv()
    S = SKIN_PALE
    B = M['blonde']
    LB = (P['b0'], P['b1'], P['b2'])
    cx = 24
    hm = head(cx, 12, 21, 24, chinw=7, n=2.3, crown=0.34)
    # klanning: rak, smal axel
    body = bust(cx, 14, 40, drop=4, neck=5)
    c.fill(body, LB, lit=1, sh=2)
    c.paint(pts('12,44 11,46 36,44 37,46'), P['b2'])
    c.paint(pts('13,42 14,41 15,41'), hx('c4e0f2'))
    # forklade med stearinflackar
    bib = spans(43, [(18, 30)] * 5)
    c.fill(bib, M['parch'], lit=1, sh=1)
    c.paint(line(18, 43, 16, 40) | line(30, 43, 32, 40), P['p1'])
    c.paint(line(19, 43, 17, 40) | line(29, 43, 31, 40), P['p0'])
    c.paint(pts('20,44 21,44 20,45 20,46 27,45 28,45 27,46 28,46 28,47 24,46'), P['wh'])
    c.paint(pts('21,45 29,46 25,46'), P['p2'])
    # lang hals + liten rund krage
    neck(c, S, 21, 27, 34, 40)
    c.paint(pts('19,40 20,40 21,41 22,41 23,42 25,42 26,41 27,41 28,40 29,40 20,41 28,41 22,42 26,42'), P['wh'])
    c.paint(pts('20,42 21,42 27,42 28,42 23,43 25,43'), P['f3'])
    c.paint(pts('24,42'), P['g2'])
    c.paint(pts('24,43'), P['g3'])
    draw_head(c, hm, S)
    ear(c, 11, 22, S)
    c.paint(pts('12,27'), P['wh'])
    c.paint(pts('12,28'), P['f3'])
    f = dict(skin=S, fx=25, ey=22, lx=17, rx=27, iris=P['b2'], brow=P['g3'], nose='small', lip=hx('a3483f'), my=31,
             mouths=dict(neutral='smile'), sweat=(37, 14), blush=True)
    face(c, f, ex)
    c.paint(pts('18,28 19,28'), S['hi'], S['line'])
    # slatt, mittbenat har som foljer hjassan
    hair = {q for q in grow(hm) if q[1] <= 18} - spans(15, [(23, 25), (20, 28), (18, 30), (16, 32), (15, 33)])
    hair |= spans(19, [[(13, 13), (35, 35)], [(13, 13), (35, 35)]])
    c.fill(hair, B, lit=1, sh=1)
    c.cast(hair, hm, S['sh'], dy=1)
    c.paint(pts('24,13 24,14'), P['g3'])
    c.paint(pts('17,16 18,15 19,14 15,18 21,14'), HI_BLOND)
    c.paint(pts('28,14 29,15 31,16 32,17 33,18'), P['g3'])
    # flatkrans: en tjock flata lagd runt hjassan, knut for knut (ritas fran hoger sa att varje knut syns hel)
    n = 8
    for i in reversed(range(n)):
        a = math.radians(196 + (344 - 196) * i / (n - 1))
        x = 24 + 12.0 * math.cos(a)
        y = 16.2 + 9.0 * math.sin(a)
        blob = ell(x, y, 3.1, 2.9)
        c.fill(blob, B, lit=1, sh=1)
        c.paint(edge(blob, 'r'), P['g4'])
        xi, yi = int(round(x)), int(round(y))
        c.paint({(xi - 1, yi - 1), (xi - 2, yi)}, HI_BLOND)
        c.paint({(xi + 1, yi - 1), (xi, yi), (xi - 1, yi + 1)}, P['g3'])
    # ljusknippe (doppade ljus, hopknutna)
    for (x, top) in ((5, 36), (8, 33), (11, 37)):
        c.fill(rect(x, top, x + 1, 47), (P['wh'], P['p0'], P['p1']), lit=1, sh=1)
        c.px(x, top, P['wh'])
        c.px(x, top - 1, P['w3'])
        c.px(x + 1, top + 2, P['p1'])
    c.paint(rect(4, 42, 13, 42), P['r2'])
    c.paint(rect(4, 43, 13, 43), P['r3'])
    c.paint(pts('5,42 8,42'), P['r1'])
    return c


# ------------------------------------------------------------------ oskar
def oskar(ex):
    c = Cv()
    S = SKIN_ROSY
    G = M['greyd']
    cx = 25
    hm = head(cx, 17, 25, 20, chinw=15, n=3)
    # skjorta + vast
    body = bust(cx, 19, 38, drop=6, neck=8)
    c.fill(body, M['cream'], lit=1, sh=2)
    vest = {q for q in body if 14 <= q[0] <= 36} - poly([(19, 37), (31, 37), (25, 47)])
    c.fill(vest, M['wine'], lit=1, sh=1)
    c.paint(edge(vest, 'r') & {q for q in vest if q[0] < 25}, hx('521c2a'))
    c.paint(pts('21,45 29,45'), P['g1'])
    c.paint(pts('21,46 29,46'), P['g3'])
    c.paint(pts('9,43 8,45 8,47 41,43 42,45'), P['p1'])
    c.paint(pts('25,43 25,45 25,47'), P['f3'])
    neck(c, S, 21, 29, 35, 38)
    # fluga
    c.stamp(21, 38, ["gg.....gg", "gGg.d.gGg", "gGGgDgGGd", "gGg.d.gGd", "gg.....dd"],
            dict(g=P['g2'], G=P['g1'], d=P['g3'], D=P['g4']))
    draw_head(c, hm, S)
    f = dict(skin=S, fx=26, ey=24, lx=18, rx=28, iris=P['f0'], brow=P['f3'], bushy=True, eyes='small', nose='big',
             nosecol=hx('e09272'), lip=hx('8a3b3a'), my=34, mouths=dict(neutral='soft', happy='happy', talk='talk_s'),
             sweat=(39, 14), blush=False)
    face(c, f, ex)
    # glasogon pa nastippen (halvmanar), blicken gar over dem
    gl = dict(g=P['n3'], b=mix(S['base'], P['b0'], 0.4), W=P['wh'])
    c.stamp(18, 28, ["g.....g", "gbWbbbg", ".ggggg."], gl, ol=S['line'])
    c.stamp(29, 28, ["g.....g", "gbWbbbg", ".ggggg."], gl, ol=S['line'])
    c.paint(pts('14,28 15,28 16,28 17,28 36,28 37,28'), P['n3'], S['line'])
    # polisonger
    sbl = spans(23, [(12, 13), (12, 14), (12, 14), (12, 14), (12, 15), (12, 15), (12, 15), (13, 16), (13, 16), (14, 17), (15, 17)])
    sbr = spans(23, [(36, 37), (36, 37), (35, 37), (35, 37), (35, 37), (34, 37), (34, 37), (34, 36), (33, 36), (33, 35), (33, 34)])
    c.fill(sbl, G, lit=1, sh=1)
    c.fill(sbr, G, lit=1, sh=1)
    c.paint(pts('12,24 13,26 13,28 14,30 15,32'), P['f4'])
    c.paint(pts('36,26 36,28 35,30 34,32'), P['f1'])
    # rufsigt har: tofsar at alla hall, hog panna
    tuft = poly([(11, 25), (7, 25), (9, 22), (3, 20), (8, 18), (4, 14), (10, 14), (9, 9), (14, 11), (16, 7), (20, 9), (24, 6),
                 (29, 9), (32, 7), (36, 11), (41, 9), (40, 14), (45, 15), (41, 18), (45, 22), (40, 22), (41, 26), (38, 23),
                 (36, 19), (25, 15), (14, 19)])
    hair = (tuft | {q for q in grow(hm) if q[1] <= 20}) - spans(18, [(20, 31), (17, 34), (16, 35), (15, 35)])
    c.fill(hair, G, lit=1, sh=1)
    c.cast(hair, hm, S['sh'], dy=1)
    c.paint(pts('12,15 13,14 14,13 16,11 17,10 18,9 22,12 23,11 25,9 26,8 9,19 8,19 7,20 15,16 16,15 30,11 21,15 12,22 11,22'), P['f4'])
    c.paint({q for q in edge(sbl, 'u')} | pts('12,22 13,22 36,22 37,22'), P['f1'])
    c.paint(pts('33,10 34,13 35,14 37,15 38,16 39,18 40,19 41,20 31,14 32,15 28,13 37,12 24,13 25,14 39,23 42,16'), P['f1'])
    # hopfallt paraply under armen
    T = M['teal']
    can = poly([(2, 31), (7, 30), (13, 48), (5, 48)])
    c.fill(can, T, lit=1, sh=1)
    c.paint(line(5, 32, 8, 47) | line(4, 36, 6, 47), P['t3'])
    c.paint(line(3, 32, 5, 40), P['t0'])
    c.paint(rect(3, 37, 10, 37) & can, P['g2'])
    c.paint(rect(3, 38, 10, 38) & can, P['g3'])
    # krokigt handtag i tra
    c.paint(line(4, 30, 3, 25) | line(5, 30, 4, 25), P['w1'])
    c.paint(pts('4,24 5,23 6,23 7,23 8,24 8,25 8,26'), P['w1'])
    c.paint(pts('5,24 6,24 7,24 7,25'), P['w2'])
    c.paint(pts('3,25 4,24 5,23'), P['w0'])
    c.paint(pts('8,26 8,25'), P['w2'])
    # skjortarm over paraplyet
    arm = spans(42, [(9, 14), (9, 15), (10, 15), (10, 15), (10, 15), (10, 15)])
    c.fill(arm, M['cream'], lit=1, sh=1)
    return c


# ------------------------------------------------------------------ mirabel
def mirabel(ex):
    c = Cv()
    S = SKIN_TAN
    CH = M['chestnut']
    L = M['lila']
    T = M['teal']
    cx = 24
    hm = head(cx, 13, 20, 24, chinw=6, n=2.2, crown=0.32)
    # langa lockar bakom
    for (x, y, r) in ((11.5, 23, 3.6), (10.5, 29, 3.8), (11, 35, 3.6), (12, 40, 3.2), (36.5, 23, 3.6), (37.5, 29, 3.8), (37, 35, 3.6), (36, 40, 3.2)):
        curl(c, x, y, r, CH, P['w0'], P['w4'])
    # sjal
    body = bust(cx, 16, 40, drop=4, neck=5)
    c.fill(body, L, lit=1, sh=2)
    c.paint(poly([(21, 40), (27, 40), (24, 45)]), S['sh'])
    c.paint(line(20, 40, 24, 46) | line(28, 40, 24, 46), L[0])
    c.paint(line(19, 40, 23, 46) | line(29, 40, 25, 46), L[2])
    c.paint(pts('11,43 14,45 17,47 31,47 34,45 37,43 12,47 36,47'), P['g2'])
    c.paint(pts('9,45 8,47 39,45 40,47'), L[2])
    # brosch: manskara
    c.stamp(22, 44, [".gG.", "gG..", "gG..", ".gg."], dict(g=P['g2'], G=P['g0']))
    neck(c, S, 21, 27, 35, 40)
    draw_head(c, hm, S)
    f = dict(skin=S, fx=25, ey=23, lx=17, rx=26, iris=P['g3'], brow=P['w4'], nose='long', eyes='smug', lip=hx('9c2f3a'), my=34,
             mouths=dict(neutral='smirk', happy='happy_c'), sweat=(36, 14), blush=False,
             browo=dict(neutral=(0, -1), blink=(0, -1)))
    face(c, f, ex)
    c.paint(pts('18,29 19,29'), S['hi'], S['line'])
    c.px(30, 31, P['w4'], S['line'])
    # lockar framfor oronen
    for (x, y, r) in ((13, 23, 2.8), (12.5, 28, 2.8), (13.5, 33, 2.6), (35, 23, 2.8), (35.5, 28, 2.8), (34.5, 33, 2.6)):
        curl(c, x, y, r, CH, P['w0'], P['w4'])
    # sjalett med myntrad
    scarf = {q for q in grow(grow(hm)) | ell(24, 15, 12.5, 6.5) if q[1] <= 18} - spans(17, [(20, 29), (17, 31)])
    c.fill(scarf, T, lit=2, sh=1)
    c.paint(pts('15,12 16,11 17,10 19,10 14,14 21,11'), P['t0'])
    for (x, y) in scarf:
        if (x + 2 * y) % 6 == 0 and y % 2 == 0 and (x + 1, y) in scarf and (x - 1, y) in scarf and (x, y - 1) in scarf and (x, y + 1) in scarf:
            c.px(x, y, P['g2'])
    c.cast(scarf, hm, S['sh'], dy=1)
    edge_y = {x: max(y for (xx, y) in scarf if xx == x) for x in range(13, 36)}
    for x in range(14, 35, 3):
        y = edge_y[x] + 1
        c.px(x, y, P['g1'])
        c.px(x + 1, y, P['g2'])
        c.px(x, y + 1, P['g2'])
        c.px(x + 1, y + 1, P['g3'])
    # knut med tva andar
    c.fill(ell(37, 17, 2.4, 2.4), T, lit=1, sh=1)
    c.fill(poly([(37, 19), (41, 22), (42, 27), (39, 25)]) | poly([(36, 19), (38, 23), (37, 28), (35, 23)]), T, lit=1, sh=1)
    # stora orhangen
    ring = [".gg.", "g..g", "g..G", "g..G", ".GG."]
    c.stamp(11, 30, ring, dict(g=P['g1'], G=P['g2']))
    c.stamp(34, 30, ring, dict(g=P['g1'], G=P['g3']))
    # langt pipskaft
    bl = dict(e=P['r1'], g=P['g1'], w=P['w4'], W=P['w1'], b=P['w2'], d=P['w3'])
    if ex == 'shock':
        c.paint(line(31, 41, 42, 44), P['p0'])
        c.stamp(41, 41, ["wegw", "Wbbd", ".bd."], bl)
    else:
        c.paint(line(28, 35, 42, 40), P['p0'])
        c.paint(pts('28,35 29,35'), P['p2'])
        c.stamp(41, 36, ["wegw", "Wbbd", "Wbbd", ".bd."], bl)
    return c


# ------------------------------------------------------------------ bram
def bram(ex):
    c = Cv()
    S = SKIN_ROSY
    RD = M['red']
    cx = 22
    hm = head(cx, 16, 26, 20, chinw=16, n=3)
    # lockar bakom
    # skjorta + rutig lappad vast
    body = bust(cx, 21, 38, drop=6, neck=9)
    c.fill(body, M['cream'], lit=1, sh=2)
    vest = {q for q in body if 9 <= q[0] <= 35} - poly([(16, 37), (28, 37), (22, 48)])
    for (x, y) in vest:
        col = P['gr1']
        if x % 4 == 1:
            col = P['gr0']
        if y % 4 == 1:
            col = P['gr0'] if x % 4 != 1 else P['g1']
        if (x + 1, y) not in vest and x > 22:
            col = P['t3']
        c.px(x, y, col)
    c.paint(edge(vest, 'r') & {q for q in vest if q[0] < 22}, P['t3'])
    # lappar
    c.fill(rect(10, 42, 14, 46), M['blue'], lit=1, sh=1)
    c.paint(pts('10,41 12,41 14,41 15,43 15,45 9,43 9,45'), P['p0'])
    c.fill(rect(29, 43, 32, 46), M['redc'], lit=1, sh=1)
    c.paint(pts('28,44 28,46 30,42 32,42'), P['p0'])
    c.paint(pts('3,44 2,46 41,44 42,46'), P['p1'])
    draw_head(c, hm, S)
    ear(c, 7, 23, S)
    ear(c, 35, 24, S, 'r')
    f = dict(skin=S, fx=23, ey=24, lx=15, rx=25, iris=P['t2'], brow=RD[2], nose='button', nosecol=hx('e88f78'),
             mouths={k: None for k in EXPR}, sweat=(4, 15), blush=2)
    face(c, f, ex)
    # skagg: lockig krans runt kaken
    beard = ({q for q in grow(grow(hm)) if q[1] >= 28} | ell(22, 36, 12, 6.5)) - spans(26, [(14, 30), (13, 31), (13, 31), (14, 30), (15, 29), (17, 27)])
    beard &= rect(0, 0, 47, 44)
    c.fill(beard, RD, lit=1, sh=2)
    for (x, y, r) in ((9.5, 31, 2.6), (11, 36, 2.8), (15, 40, 2.8), (20, 42, 2.8), (25, 42, 2.8), (30, 40, 2.8), (33.5, 36, 2.8), (34.5, 31, 2.6)):
        curl(c, x, y, r, RD, HI_RED, RD[2])
    c.paint(pts('16,36 17,37 21,38 22,38 27,37 28,36 13,33 31,33 18,35 19,36 26,36 27,35 20,37 25,37'), RD[2])
    c.paint(pts('14,34 18,38 24,39'), HI_RED)
    # mustasch
    mo = spans(30, [[(18, 21), (24, 27)], [(16, 21), (24, 29)], [(15, 20), (25, 30)], [(15, 17), (28, 30)]])
    c.fill(mo, RD, lit=1, sh=1)
    c.paint(pts('18,31 19,30 25,30'), HI_RED)
    # mun
    if ex in ('neutral', 'blink'):
        c.paint(pts('19,33 20,34 21,34 22,34 23,34 24,34 25,34 26,33'), DARKM)
        c.paint(pts('20,33 21,33 22,33 23,33 24,33 25,33'), P['wh'])
    elif ex == 'talk':
        c.paint(rect(20, 33, 25, 35), DARKM)
        c.paint(pts('21,33 22,33 23,33 24,33'), P['wh'])
        c.paint(pts('21,35 22,35 23,35 24,35'), P['r1'])
    elif ex == 'nervous':
        c.paint(rect(19, 33, 26, 35), DARKM)
        c.paint(pts('20,34 22,34 24,34'), P['wh'])
        c.paint(pts('21,34 23,34 25,34'), P['f3'])
    elif ex == 'shock':
        c.paint(spans(33, [(21, 24), (20, 25), (20, 25), (20, 25), (21, 24)]), DARKM)
        c.paint(pts('21,33 22,33 23,33 24,33'), P['wh'])
        c.paint(pts('22,37 23,37 22,36 23,36'), P['r1'])
    else:
        c.paint(spans(33, [(18, 27), (19, 26), (20, 25), (21, 24)]), DARKM)
        c.paint(pts('19,33 20,33 21,33 22,33 23,33 24,33 25,33 26,33'), P['wh'])
        c.paint(pts('21,35 22,35 23,35 24,35 22,36 23,36'), P['r1'])
    # krulligt har
    top = ((12, 17, 3.6), (15.5, 13, 3.6), (20.5, 11, 3.6), (25.5, 11.5, 3.6), (30, 14, 3.6), (33, 18, 3.4), (23, 9.5, 3.2), (9.5, 19.5, 2.8), (34.5, 20, 2.6))
    c.fill(ell(22.5, 14.5, 9.5, 5), RD, lit=1, sh=1)
    for (x, y, r) in top:
        curl(c, x, y, r, RD, HI_RED, RD[2])
    fr = ell(15, 18.6, 2.6, 2.2) | ell(20, 17.2, 2.8, 2.4) | ell(25, 17.4, 2.8, 2.4) | ell(29.5, 18.8, 2.4, 2.2)
    c.fill(fr, RD, lit=1, sh=1)
    c.paint(pts('14,18 19,16 24,16 29,18'), HI_RED)
    c.paint(pts('17,19 22,19 27,19'), RD[2])
    c.cast(fr, hm, S['sh'], dy=1)
    # marionett pa axeln
    up = ex in ('shock', 'happy')
    W_ = dict(h=P['w0'], w=P['w1'], d=P['w2'], k=P['n1'], r=P['b2'], R=P['b1'], y=P['g2'], t=P['r1'], T=P['r2'], D=P['r3'], m=P['r2'])
    # styrkors
    c.paint(line(37, 19, 46, 17), P['w1'])
    c.paint(line(40, 16, 42, 21), P['w2'])
    for q in line(38, 20, 38 if not up else 37, 34 if not up else 30) | line(45, 18, 45 if not up else 46, 34 if not up else 30):
        if q not in c.p:
            c.px(q[0], q[1], P['f2'])
            c.noline.add(q)
    c.stamp(38, 23, ["...y....", "...rR...", "..rrRr..", ".rrRRrr.", ".hhwwwd.", ".hkwkwd.", ".hwwwwd.", "..wmmd.."], W_)
    c.stamp(39, 31, ["tTTTTD", "tTyTTD", "tTTTTD", "tTyTTD", ".TTTD."], W_)
    if up:
        c.paint(pts('38,30 37,30 45,30 46,30'), P['r2'])
        c.paint(pts('37,29 46,29'), P['w0'])
    else:
        c.paint(pts('38,32 38,33 45,32 45,33'), P['r2'])
        c.paint(pts('38,34 45,34'), P['w0'])
    c.paint(pts('40,36 40,37 43,36 43,37'), P['w1'])
    c.paint(pts('40,38 43,38 39,38 44,38'), P['b3'])
    return c


CHARS = dict(tilda=tilda, oskar=oskar, mirabel=mirabel, bram=bram)
