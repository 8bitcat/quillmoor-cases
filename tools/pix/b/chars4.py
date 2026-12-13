# -*- coding: utf-8 -*-
"""Portratt: marlow, nell, percy och katten blot."""
from eng import *
from face import *


def marlow(ex):
    c = Cv()
    S = SKIN_TAN
    W = M['white']
    NV = M['navy']
    cx = 24
    hm = head(cx, 13, 23, 22, chinw=15, n=3)
    # rock
    body = bust(cx, 20, 37, drop=5, neck=8)
    c.fill(body, NV, lit=1, sh=2)
    c.paint(line(17, 38, 22, 47) | line(31, 38, 26, 47), P['n2'])
    c.paint(line(16, 38, 21, 47), P['b1'])
    c.paint(pts('5,44 4,46 43,44 44,46'), P['n2'])
    for (x, y) in ((16, 43), (16, 46), (32, 43), (32, 46)):
        c.px(x, y, P['g1'])
        c.px(x + 1, y, P['g3'])
    # axeltrass
    c.paint(pts('8,40 9,39 10,39 11,38 38,38 39,39 40,39 41,40'), P['g2'])
    # polokrage
    c.fill(spans(34, [(19, 29), (18, 30), (18, 30), (19, 29), (21, 27)]), M['cream'], lit=1, sh=1)
    c.paint(pts('20,35 22,35 24,35 26,35 28,35 21,37 23,37 25,37 27,37'), P['p1'])
    draw_head(c, hm, S, rs=3)
    ear(c, 10, 22, S)
    squint = ex in ('neutral', 'talk', 'blink', 'nervous')
    f = dict(skin=S, fx=25, ey=22, lx=17, rx=27, iris=P['b2'], brow=P['wh'], bushy=True, eyes='small', nose='big', nosecol=hx('e09272'),
             mouths={k: None for k in EXPR}, sweat=(37, 17), blush=True, righteye=not squint)
    face(c, f, ex)
    if squint:
        # kisande oga med kraksparr
        c.paint(pts('27,23 28,23 29,23 30,23 31,23 32,22'), hx('2a2233'), S['line'])
        c.paint(pts('28,24 29,24 30,24'), S['sh'], S['line'])
        c.paint(pts('33,24 34,23 34,25'), S['deep'], S['line'])
    # kort vitt skagg
    beard = ({q for q in grow(hm) if q[1] >= 28} | spans(21, [[(12, 13), (35, 36)]] * 7)) - spans(28, [(20, 30), (21, 29)])
    beard |= spans(36, [(17, 31), (20, 28)])
    c.fill(beard, W, lit=1, sh=2)
    c.paint(pts('14,30 15,32 17,34 19,35 22,36 16,31 18,33'), P['wh'])
    c.paint(pts('31,33 32,31 33,29 29,35 27,36 30,34 24,35'), P['f2'])
    mo = spans(29, [[(20, 24), (26, 30)], [(19, 23), (27, 31)]])
    c.fill(mo, W, lit=1, sh=1)
    c.paint(pts('20,30 19,30'), P['wh'])
    # mun
    D = hx('4a1f2a')
    if ex == 'talk':
        c.paint(rect(23, 31, 27, 32), D)
        c.paint(pts('24,32 25,32 26,32'), P['r1'])
    elif ex == 'shock':
        c.paint(rect(23, 31, 27, 34), D)
        c.paint(pts('24,31 25,31 26,31'), P['wh'])
        c.paint(pts('24,34 25,34 26,34'), P['r1'])
    elif ex == 'happy':
        c.paint(pts('22,31 23,32 24,32 25,32 26,32 27,32 28,31'), D)
        c.paint(pts('23,31 24,31 25,31 26,31 27,31'), P['wh'])
    elif ex == 'nervous':
        c.paint(rect(22, 31, 28, 32), D)
        c.paint(pts('23,31 25,31 27,31 24,32 26,32'), P['wh'])
    else:
        c.paint(pts('23,31 24,31 25,31 26,31 27,31'), hx('7a3a34'))
    # kort svart pipa at vanster
    bl = dict(e=P['r1'], g=P['g1'], w=P['n0'], W=P['f0'], b=P['n2'], d=P['n1'])
    if ex == 'shock':
        c.paint(line(20, 34, 14, 39), P['n2'])
        c.stamp(10, 38, ["wegw", "Wbbd", "Wbbd", ".bd."], bl)
    else:
        c.paint(line(22, 32, 14, 34) | line(21, 33, 15, 34), P['n2'])
        c.paint(pts('18,33 19,33'), P['f4'])
        c.stamp(9, 30, ["wegew", "Wbbbd", "Wbbbd", "Wbbbd", ".bbd."], bl)
    # kaptensmossa
    top = spans(2, [(14, 34), (11, 37), (9, 39), (8, 40), (8, 40), (9, 39), (10, 38)])
    c.fill(top, W, lit=2, sh=2)
    c.paint(pts('12,6 13,7 34,3 36,4'), P['w_'])
    band = rect(12, 9, 36, 12)
    c.fill(band, (P['b3'], P['n2'], P['n1']), lit=1, sh=1)
    c.paint(spans(12, [(12, 36)]), P['g3'])
    c.stamp(22, 7, ["..g..", ".gGg.", "..g..", "g.g.d", ".ggd."], dict(g=P['g2'], G=P['g0'], d=P['g3']))
    peak = spans(13, [(12, 37), (14, 36), (18, 33)])
    c.fill(peak, (P['n3'], P['n2'], P['n1']), lit=1, sh=1)
    c.paint(pts('15,13 16,13 17,13 18,13'), P['f0'])
    c.cast(peak, hm, S['deep'], dy=1)
    c.cast(peak, hm, S['sh'], dy=2) if False else None
    return c


def nell(ex):
    c = Cv()
    S = SKIN_TAN
    BR = M['brown']
    cx = 24
    hm = head(cx, 13, 22, 23, chinw=9, n=2.5)
    curls_back = ((10.5, 22, 3.6), (9.5, 28, 3.8), (11.5, 34, 3.4), (37.5, 22, 3.6), (38.5, 28, 3.8), (36.5, 34, 3.4))
    for (x, y, r) in curls_back:
        c.fill(ell(x, y, r, r), BR, lit=1, sh=1)
    # blus med uppkavlade armar, forklade
    body = bust(cx, 20, 38, drop=6, neck=8)
    c.fill(body, M['cream'], lit=1, sh=2)
    arms = {q for q in body if (q[0] <= 9 or q[0] >= 39) and q[1] >= 44}
    c.fill(arms, (S['hi'], S['base'], S['sh']), lit=1, sh=1, ol=S['line'])
    c.paint({q for q in body if (q[0] <= 10 or q[0] >= 38) and q[1] == 43}, P['p2'])
    c.paint({q for q in body if (q[0] <= 10 or q[0] >= 38) and q[1] == 42}, P['p0'])
    bib = spans(41, [(17, 31), (16, 32), (16, 32), (16, 32), (16, 32), (16, 32), (16, 32)])
    c.fill(bib, M['green'], lit=1, sh=1)
    c.paint(line(17, 41, 14, 38) | line(31, 41, 34, 38), P['gr1'])
    c.paint(line(18, 41, 15, 38) | line(30, 41, 33, 38), P['gr0'])
    c.paint(spans(45, [(20, 28)]), P['t3'])
    c.paint(pts('20,46 20,47 28,46 28,47'), P['t3'])
    neck(c, S, 20, 28, 34, 38)
    c.paint(pts('19,38 20,39 21,40 27,40 28,39 29,38'), P['wh'])
    draw_head(c, hm, S)
    f = dict(skin=S, fx=25, ey=23, iris=hx('43291a'), brow=BR[2], bushy=False, nose='snub', lip=hx('8a3b3a'), my=32,
             mouths=dict(neutral='gap' if False else 'smile', nervous='grimace'), sweat=(38, 17), blush=True)
    face(c, f, ex)
    c.paint(pts('18,29 19,29'), S['hi'], S['line'])
    # lockar framfor oronen och i pannan
    for (x, y, r) in ((12, 21, 2.8), (11.5, 26, 2.8), (36, 21, 2.8), (36.5, 26, 2.8), (13, 31, 2.4), (35, 31, 2.4)):
        c.fill(ell(x, y, r, r), BR, lit=1, sh=1)
        c.px(int(x) - 1, int(y) - 1, hx('a87248'))
        c.px(int(x) + 1, int(y) + 1, P['w4'])
    fr = ell(17, 18.2, 2.6, 2) | ell(22, 17.8, 2.6, 2) | ell(27.5, 17.8, 2.6, 2) | ell(32, 18.2, 2.4, 2)
    c.fill(fr, BR, lit=1, sh=1)
    c.paint(pts('16,17 21,17 27,17 31,17'), hx('a87248'))
    c.cast(fr, hm, S['sh'], dy=1)
    # huvudduk med knut upptill
    RC = M['redc']
    scarf = (ell(24, 14, 13, 5.6) | {q for q in grow(grow(hm)) if q[1] <= 16}) - {q for q in fr}
    scarf = {q for q in scarf if q[1] <= 17}
    c.fill(scarf, RC, lit=2, sh=1)
    for (x, y) in scarf:
        if ((x % 4 == 0 and y % 4 == 0) or (x % 4 == 2 and y % 4 == 2)) and (x + 1, y) in scarf and (x - 1, y) in scarf and (x, y - 1) in scarf:
            c.px(x, y, P['wh'])
    c.paint(spans(16, [(13, 35)]) & scarf, P['r3'])
    ears = poly([(22, 10), (17, 4), (21, 5), (24, 8)]) | poly([(25, 10), (31, 4), (27, 5), (24, 8)])
    c.fill(ears, RC, lit=1, sh=1)
    c.fill(rect(22, 7, 26, 10), RC, lit=1, sh=1)
    c.paint(pts('23,8 24,8'), P['r0'])
    # apple i handen
    hand = spans(40, [(35, 40), (34, 41), (34, 41), (34, 41), (35, 41), (35, 40), (35, 40), (35, 40)])
    c.fill(hand, (S['hi'], S['base'], S['sh']), lit=1, sh=1, ol=S['line'])
    c.paint(pts('36,42 37,42 38,42 39,42 36,40 38,40'), S['sh'], S['line'])
    apple = ell(37.5, 35.5, 3.9, 3.6)
    c.fill(apple, (P['r1'], P['r2'], P['r3']), lit=1, sh=1)
    c.paint(pts('35,34 36,33'), P['r0'])
    c.paint(pts('38,31 38,30'), P['w3'])
    c.paint(pts('39,30 40,29 40,30 41,29'), P['gr0'])
    return c


def percy(ex):
    c = Cv()
    S = SKIN_PALE
    RD = M['red']
    cx = 24
    hm = head(cx, 12, 20, 24, chinw=7, n=2.3)
    # nackhar
    c.fill(spans(14, [(13, 35)] * 8 + [(14, 34)] * 2), RD, lit=1, sh=1)
    # dragspel i hornet
    acc = rect(2, 40, 10, 47)
    c.fill(acc, M['wine'], lit=1, sh=1)
    for x in (4, 6, 8):
        c.paint(line(x, 41, x, 47), P['p0'])
        c.paint(line(x + 1, 41, x + 1, 47), P['r3'])
    c.paint(rect(2, 40, 10, 40), P['g2'])
    # skjorta + randig vast
    body = bust(cx, 14, 39, drop=4, neck=5)
    c.fill(body, M['linen'], lit=1, sh=2)
    vest = {q for q in body if 14 <= q[0] <= 34} - poly([(19, 38), (29, 38), (24, 47)])
    for (x, y) in vest:
        c.px(x, y, P['t2'] if x % 3 == 0 else (P['p0'] if x % 3 == 1 else P['p1']))
    c.paint(edge(vest, 'r') & {q for q in vest if q[0] < 24}, P['t3'])
    c.paint(edge(vest, 'l') & {q for q in vest if q[0] > 24}, P['t3'])
    c.paint(pts('24,43 24,45'), P['f3'])
    # dragspelsrem
    for k, col in ((0, P['w0']), (1, P['w1']), (2, P['w2'])):
        c.paint(line(31 - k, 39, 13 - k, 47), col, only=body)
    c.paint(pts('24,42 23,42 23,43 24,43'), P['g2'])
    # fluga
    c.stamp(20, 38, ["rr...rr", "rRrdrRr", "rr...rr"], dict(r=P['r2'], R=P['r1'], d=P['r3']))
    neck(c, S, 21, 27, 34, 38)
    draw_head(c, hm, S)
    ear(c, 12, 22, S)
    ear(c, 34, 23, S, 'r')
    f = dict(skin=S, fx=25, ey=22, lx=17, rx=26, iris=P['t2'], brow=RD[2], nose='snub', eyes='big', lip=hx('a3483f'), my=31,
             mouths=dict(neutral='smirk'), sweat=(35, 16), browo=dict(neutral=(0, -1), blink=(0, -1)),
             freckles=((19, 27), (21, 28), (29, 27), (31, 28)))
    face(c, f, ex)
    # lugg at sidan
    fr = spans(13, [(15, 33), (14, 34), (13, 34), [(13, 24), (31, 34)], [(13, 21), (33, 34)], [(13, 18), (33, 34)], [(13, 15), (34, 34)],
                    [(13, 14)], [(13, 14)], [(13, 13)]])
    c.fill(fr, RD, lit=1, sh=1)
    c.paint(pts('15,15 16,15 17,16 18,16 14,17 20,15 21,15'), hx('f7ab6c'))
    c.paint(pts('22,16 23,16 19,17 20,17 16,18 17,18'), RD[2])
    c.cast(fr, hm, S['sh'], dy=1)

    # halmhatt (boater) pa sned
    def tilt(m):
        return {(x, y + int(round((x - 24) * 0.11))) for (x, y) in m}
    ST = M['straw']
    crown = tilt(rect(15, 3, 33, 10))
    c.fill(crown, ST, lit=1, sh=2)
    c.paint(tilt(rect(16, 3, 30, 3)), P['g0'])
    c.paint(tilt(pts('18,5 21,5 24,5 27,5 30,5 19,6 22,6 25,6 28,6')), hx('d9a54a'))
    c.paint(tilt(rect(15, 7, 33, 10)), P['r2'])
    c.paint(tilt(rect(15, 8, 33, 9)), P['b3'])
    c.paint(tilt(rect(15, 10, 33, 10)), P['r3'])
    brim = tilt(spans(11, [(7, 41), (7, 41)]))
    c.fill(brim, ST, lit=1, sh=1)
    c.paint(tilt(pts('10,11 13,11 16,11 19,11 22,11 25,11 28,11 31,11 34,11 37,11')), hx('d9a54a'))
    c.cast(brim, hm, S['sh'], dy=2)
    c.cast(brim, fr, RD[2], dy=1)
    return c


def blot(ex):
    c = Cv()
    K = (P['n3'], P['n2'], P['n1'])
    OL = INK
    # kropp
    body = ell(24, 50, 16, 14) & rect(0, 0, 47, 47)
    c.fill(body, K, lit=2, sh=2, ol=OL)
    c.paint(pts('13,41 14,40 15,39 12,43 16,39 11,45'), P['f0'], OL)
    # halsband med fjaderpennebricka
    c.fill(spans(37, [(15, 33), (14, 34), (15, 33)]), M['teal'], lit=1, sh=1)
    c.stamp(22, 39, [".ggg.", "gGggd", "ggndd", ".gdd."], dict(g=P['g2'], G=P['g0'], d=P['g3'], n=P['g4']))
    # oron
    earl = poly([(10, 22), (10, 6), (13, 7), (22, 15)])
    earr = poly([(38, 22), (38, 6), (35, 7), (26, 15)])
    c.fill(earl, K, lit=1, sh=1, ol=OL)
    c.fill(earr, K, lit=1, sh=1, ol=OL)
    c.paint(poly([(12, 17), (12, 10), (17, 15)]), P['r3'], OL)
    c.paint(poly([(36, 17), (36, 10), (31, 15)]), P['r3'], OL)
    c.paint(pts('12,12 12,13 13,13 36,12'), hx('a8505a'), OL)
    c.paint(pts('11,8 11,10 11,12'), P['f0'], OL)
    # huvud med kindtofsar
    hd = ell(24, 25, 14.2, 11) | poly([(10, 24), (6, 28), (9, 29), (7, 32), (12, 32)]) | poly([(38, 24), (42, 28), (39, 29), (41, 32), (36, 32)])
    c.fill(hd, K, lit=2, sh=2, ol=OL)
    # palsglans
    c.paint(pts('14,17 15,16 16,16 17,15 18,15 13,19 12,21 20,15 22,17 23,16 25,17 26,16'), P['f0'], OL)
    c.paint(pts('8,28 9,27 10,26 8,31'), P['f0'], OL)
    c.paint(pts('24,19 24,20 21,19 27,19'), P['n3'], OL)
    # ogon
    y, Y, g, Pp, H, L = P['g2'], P['g1'], P['g3'], P['n0'], P['wh'], P['f1']
    leg = dict(y=y, Y=Y, g=g, P=Pp, H=H, L=L, k=P['n2'], o=P['n0'])
    eyes = {
        'neutral': ([".YYyy.", "YHyPyy", "YyyPyy", "yyyPyg", ".yygg."], 22),
        'blink': (["......", "......", "L....L", ".LLLL.", "......"], 22),
        'nervous': ([".YYyy.", "YyyHPy", "YyyyPy", "yyyyPg", ".yygg."], 22),
        'shock': ([".YYyy.", "YHyyyy", "YyyPyy", "yyyPyy", "yyyyyg", ".yygg."], 21),
        'happy': (["......", ".LLLL.", "L....L", "......", "......"], 22),
    }
    rows, ey = eyes['neutral' if ex == 'talk' else ex]
    c.stamp(14, ey, rows, leg, OL)
    c.stamp(28, ey, rows, leg, OL)
    # nos och mun
    c.paint(pts('23,28 24,28 25,28'), P['r0'], OL)
    c.paint(pts('24,29'), hx('c9727a'), OL)
    M_ = P['f1']
    if ex in ('neutral', 'blink', 'nervous'):
        c.paint(pts('24,30 23,31 22,31 25,31 26,31 21,30 27,30'), M_, OL)
        if ex == 'nervous':
            c.paint(pts('21,30 27,30'), P['n2'], OL)
            c.paint(pts('21,32 27,32'), M_, OL)
    elif ex == 'talk':
        c.paint(pts('24,30 22,30 26,30'), M_, OL)
        c.paint(spans(31, [(22, 26), (23, 25), (23, 25)]), hx('7d2a35'), OL)
        c.paint(pts('24,33 24,32 23,33 25,33'), P['r0'], OL)
        c.paint(pts('22,31 26,31'), P['wh'], OL)
    elif ex == 'shock':
        c.paint(spans(30, [(23, 25), (22, 26), (22, 26), (22, 26), (23, 25)]), hx('7d2a35'), OL)
        c.paint(pts('23,33 24,33 25,33 24,34'), P['r0'], OL)
        c.paint(pts('22,31 26,31'), P['wh'], OL)
        # resta han pa hjassan
        c.paint(pts('20,13 24,12 28,13'), P['n2'], OL)
    else:
        c.paint(pts('24,30 23,31 22,31 25,31 26,31 21,30 27,30 20,29 28,29'), M_, OL)
        c.paint(pts('17,29 18,29 30,29 31,29'), hx('7d2a35'), OL)
    # morrhar
    wh = line(13, 29, 5, 27) | line(13, 31, 5, 32) | line(35, 29, 43, 27) | line(35, 31, 43, 32)
    for q in wh:
        if q in c.p:
            c.px(q[0], q[1], P['f2'], OL)
        else:
            c.px(q[0], q[1], P['f3'], OL)
            c.noline.add(q)
    # vit tass, lyft
    paw = spans(37, [(35, 40), (34, 41), (33, 42), (33, 42), (33, 42), (33, 42), (34, 41)])
    arm = rect(34, 44, 41, 47)
    c.fill(arm, K, lit=1, sh=1, ol=OL)
    c.fill(paw, M['white'], lit=1, sh=1)
    c.paint(pts('36,38 36,39 39,38 39,39'), P['f3'])
    if ex == 'nervous':
        c.stamp(40, 13, SWEAT, dict(b=P['b0'], H=P['wh'], B=P['b1']), ol=P['b3'])
    return c


CHARS = dict(marlow=marlow, nell=nell, percy=percy, blot=blot)
