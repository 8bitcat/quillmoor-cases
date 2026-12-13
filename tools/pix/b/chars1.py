# -*- coding: utf-8 -*-
"""Portratt: you, ada, bertil, corvin."""
from eng import *
from face import *


def ada(ex):
    c = Cv()
    S = SKIN_PALE
    HR = M['chestnut']
    cx = 24
    hm = head(cx, 13, 22, 24, chinw=8, n=2.4)
    # knut
    bun = ell(24, 7.2, 5.6, 4.6)
    c.fill(bun, HR, lit=2, sh=2)
    c.paint(pts('21,5 22,4 23,4 20,7'), P['w0'])
    c.paint(pts('22,9 23,10 24,10 26,8 27,7'), P['w3'])
    c.paint(pts('20,11 21,11 22,11 23,11 24,11 25,11 26,11 27,11 28,11'), P['w3'])
    # kropp: blus + laderforklade
    body = bust(cx, 15, 38, drop=5, neck=5)
    c.fill(body, M['cream'], lit=1, sh=2)
    c.paint(pts('12,43 13,44 12,46 35,44 36,45 34,47'), P['p1'])
    bib = rect(17, 43, 31, 47)
    c.fill(bib, M['leather'], lit=1, sh=1)
    c.paint(rect(17, 43, 31, 43), P['w0'])
    for x in (17, 18, 30, 31):
        c.paint(line(x, 43, x + (3 if x < 24 else -3), 39), P['w2'] if x in (18, 31) else P['w1'])
    c.paint(pts('18,43 30,43'), P['g1'])
    c.paint(pts('18,44 30,44'), P['g3'])
    # ficka med verktyg
    c.paint(rect(21, 46, 27, 47), P['w2'])
    c.paint(rect(21, 45, 27, 45), P['w3'])
    c.paint(pts('23,44 23,43'), P['f4'])
    c.paint(pts('25,44 25,43 25,42'), P['g2'])
    # hals + krage
    neck(c, S, 21, 27, 35, 40)
    c.paint(pts('19,39 20,39 20,40 21,40 21,41 22,41 28,39 27,40 28,40 26,41 27,41 29,39'), P['wh'])
    c.paint(pts('19,40 20,41 21,42 22,42 29,40 28,41 27,42 26,42'), P['p1'])
    c.paint(pts('23,41 24,41 25,41 24,42'), P['t1'])
    c.paint(pts('24,41'), P['t0'])
    # huvud
    draw_head(c, hm, S)
    ear(c, 11, 24, S)
    c.paint(pts('18,29 19,29 18,30'), S['hi'], S['line'])
    f = dict(skin=S, fx=25, ey=23, iris=P['t2'], brow=P['w3'], nose='small', lip=hx('a3483f'),
             mouths=dict(neutral='smile'), sweat=(35, 13))
    face(c, f, ex)
    # har
    hair = {q for q in grow(hm) if q[1] <= 19} - spans(16, [(23, 28), (19, 31), (16, 32), (15, 33)])
    hair |= spans(19, [(12, 13), (12, 13), (12, 12)])
    hair |= spans(19, [(34, 35), (34, 35), (35, 35)])
    c.fill(hair, HR, lit=1, sh=1)
    c.cast(hair, hm, S['sh'], dy=1)
    # slingor: ljusa och morka
    c.paint(pts('16,14 17,13 18,13 19,12 20,12 15,16 14,17 22,13 23,13'), P['w0'])
    c.paint(pts('26,13 27,14 28,15 29,16 30,13 31,14 32,15 33,17 25,12'), P['w3'])
    c.paint(pts('22,16 21,17 20,17 18,18'), P['w3'])
    # lost harslinga vid tinningen
    c.paint(pts('13,22 13,23'), P['w2'])
    # pannband + lupp
    c.paint(line(12, 18, 17, 15) | line(18, 15, 27, 14) | line(35, 16, 35, 18), P['n2'])
    lp = ["..gggg.", ".gdbbdg", "gdbWbbg", "gdbbbBG", "gdbbBBG", ".gdBBdG", "..GGGG."]
    c.stamp(28, 12, lp, dict(g=P['g2'], G=P['g3'], d=P['g4'], b=P['b0'], B=P['b1'], W=P['wh']))
    c.paint(pts('29,13 30,12'), P['g0'])
    c.paint(pts('33,11 34,11 34,12 35,12 35,13 35,14 35,15 32,11'), P['n2'])
    c.paint(pts('33,10 34,10 35,11 36,12 36,13 36,14'), P['n3'])
    # glasogon
    gl = ["..gggg..", ".g....g.", "g......g", "g......g", "g......G", ".g....G.", "..gGGG.."]
    dy = 1 if ex == 'shock' else 0
    for gx in (15, 26):
        c.stamp(gx, 21 + (dy if gx == 26 else 0), gl, dict(g=P['g2'], G=P['g3']))
    c.paint(pts('23,23 24,23 25,23'), P['g2'])
    c.paint(pts('13,24 14,24'), P['g3'])
    c.paint(pts('17,22 18,22 28,%d 29,%d' % (22 + dy, 22 + dy)), P['g0'])
    return c


def bertil(ex):
    c = Cv()
    S = SKIN_TAN
    G = M['greyd']
    cx = 24
    hm = head(cx, 7, 24, 27, chinw=18, n=3, crown=0.3)
    # kropp: stickad troja med ribbor
    body = bust(cx, 22, 36, drop=6, neck=9)
    c.fill(body, M['navy'], lit=0, sh=1)
    for (x, y) in body:
        if x % 4 == 1:
            c.px(x, y, P['n2'])
        elif x % 4 == 2 and y % 3 != 0:
            c.px(x, y, P['b2'])
        elif x % 4 == 3 and y % 3 == 1:
            c.px(x, y, P['b1'])
    draw_head(c, hm, S, rs=3)
    ear(c, 10, 20, S)
    f = dict(skin=S, fx=25, ey=19, lx=17, rx=27, iris=P['b2'], brow=P['f4'], bushy=True, eyes='small', nose='big',
             nosecol=hx('e09272'), mouths={k: None for k in EXPR}, blush=True, sweat=(38, 15))
    face(c, f, ex)
    c.paint(pts('15,21 33,21'), S['sh'], S['line'])
    # skagg
    beard = spans(22, [[(11, 13), (35, 37)], [(10, 14), (34, 38)], [(10, 14), (34, 38)], [(9, 15), (33, 39)], [(9, 16), (32, 39)],
                       [(8, 17), (31, 40)], [(8, 19), (30, 40)], (7, 41), (7, 41), (6, 42), (6, 42), (5, 43), (6, 42), (6, 42),
                       (5, 43), (6, 42), (7, 42), (7, 41), (8, 41), (8, 40), (9, 39), (10, 38), (11, 37), (12, 36), (14, 34),
                       (16, 32)])
    c.fill(beard, G, lit=2, sh=2)
    # skaggstran, ljusa at vanster och morka at hoger
    for st in ('12,26 12,27 11,28 11,29 10,30 10,31 9,32', '15,31 14,32 14,33 13,34 13,35 13,36 14,37',
               '19,34 18,35 18,36 18,37 19,38 19,39 20,40', '24,35 24,36 24,37 25,38 25,39',
               '10,37 11,38 12,39 13,40', '16,41 17,42 18,43 19,44', '22,42 22,43 23,44 23,45 24,46', '8,34 8,35'):
        c.paint(pts(st), P['f4'])
    for st in ('36,26 36,27 37,28 37,29 38,30', '31,34 32,35 32,36 33,37 33,38 32,39', '28,36 28,37 29,38 29,39 28,40',
               '36,34 37,35 37,36 36,37 36,38 35,39', '27,42 28,43 28,44 27,45', '32,42 31,43 31,44 30,45 29,46',
               '15,44 16,45 17,46', '35,42 34,43 39,33 40,34'):
        c.paint(pts(st), P['f1'])
    # mustasch: tva yviga halvor
    mo = spans(27, [[(19, 23), (27, 31)], (16, 34), (15, 35), [(14, 23), (27, 36)], [(14, 20), (30, 36)], [(14, 17), (33, 36)], [(15, 16), (34, 35)]])
    c.fill(mo, M['grey'], lit=1, sh=1)
    c.paint(pts('24,28 25,28 26,28 25,29'), P['f2'])
    c.paint(pts('17,29 18,28 19,28 20,28 30,28 31,28 16,30'), P['wh'])
    # mun under mustaschen
    D = hx('4a1f2a')
    drop = False
    if ex == 'talk':
        c.paint(rect(23, 30, 27, 32), D)
        c.paint(pts('24,32 25,32 26,32'), P['r1'])
    elif ex == 'shock':
        c.paint(rect(22, 30, 28, 34), D)
        c.paint(pts('23,30 24,30 25,30 26,30 27,30'), P['wh'])
        c.paint(pts('24,34 25,34 26,34 24,33 25,33 26,33'), P['r1'])
        drop = True
    elif ex == 'happy':
        c.paint(pts('21,30 22,31 23,32 24,32 25,32 26,32 27,32 28,31 29,30'), D)
        c.paint(pts('23,31 24,31 25,31 26,31 27,31 22,30 28,30 23,30 27,30'), P['wh'])
    elif ex == 'nervous':
        c.paint(rect(22, 30, 28, 32), D)
        c.paint(pts('23,31 25,31 27,31'), P['wh'])
        c.paint(pts('24,31 26,31'), P['f3'])
    # pipa
    bl = dict(w=P['w4'], W=P['w1'], h=P['w0'], b=P['w2'], d=P['w3'], e=P['r1'], g=P['g1'])
    if not drop:
        c.paint(line(28, 31, 35, 33) | line(28, 32, 35, 34), P['w3'])
        c.paint(line(28, 31, 34, 32), P['w2'])
        c.stamp(35, 28, ["wegew", "Whhbd", "Whbbd", "Whbbd", "Wbbbd", ".bbd."], bl)
    else:
        # tappad pipa, pa vag ner
        c.paint(line(31, 40, 36, 43) | line(31, 41, 35, 43), P['w3'])
        c.stamp(35, 42, ["wegew", "Whhbd", "Whbbd", "Wbbbd", ".bbd."], bl)
    # sydvast: kupig kulle och brett, sluttande bratte
    Y = M['yellow']
    crown = ell(24, 8.5, 11.2, 8) & rect(0, 0, 47, 8)
    brim = spans(8, [(11, 37), (8, 40), (6, 42), (4, 44), [(3, 17), (31, 45)], [(2, 11), (37, 46)], [(2, 8), (40, 46)], [(3, 6), (42, 45)]])
    c.fill(brim, Y, lit=1, sh=1)
    c.paint({q for q in brim if q[1] >= 10 and (q[0], q[1] + 1) not in brim}, P['g3'])
    c.paint({q for q in brim if q[1] >= 10 and (q[0], q[1] + 1) not in brim and q[0] > 30}, P['g4'])
    c.fill(crown, Y, lit=2, sh=2)
    c.paint(line(24, 1, 24, 8) | line(18, 2, 16, 8) | line(30, 2, 32, 8), P['g3'])
    c.paint(pts('15,4 16,3 17,2 14,6 20,3 20,4 21,2 26,3 26,4'), P['g0'])
    c.paint(spans(8, [(12, 36)]), P['g3'])
    c.paint(pts('8,9 9,9 10,9 6,10 7,10 4,12 5,11 3,13 3,14 38,9 39,10'), P['g0'])
    c.cast(brim, hm, S['deep'], dy=1)
    c.cast(brim, hm, S['sh'], dy=2)
    return c


def corvin(ex):
    c = Cv()
    S = SKIN_PALE
    K = M['black']
    PL = M['plum']
    cx = 24
    hm = head(cx, 11, 18, 27, chinw=5, n=2.1, crown=0.3)
    # nackhar
    c.fill(spans(14, [(14, 33)] * 9 + [(15, 32)] * 2), K, lit=0, sh=1)
    # kropp
    body = bust(cx, 13, 40, drop=4, neck=5)
    c.fill(body, PL, lit=1, sh=2)
    # slag
    c.paint(line(17, 41, 22, 47) | line(31, 41, 26, 47), PL[2])
    c.paint(line(16, 41, 21, 47) | line(18, 41, 23, 47), PL[0])
    c.paint(pts('13,43 12,45 12,47 36,44 36,46'), PL[2])
    # skjortbrost + kravatt
    c.paint(poly([(20, 40), (28, 40), (25, 47), (23, 47)]), P['wh'])
    c.paint(pts('20,40 21,40 27,40 28,40 20,41 28,41'), P['w_'])
    cr = spans(40, [(22, 26), (22, 26), (23, 25), (22, 26), (22, 26), (23, 25), (23, 25), (24, 24)])
    c.fill(cr, M['wine'], lit=1, sh=1)
    c.paint(pts('24,43'), P['t0'])
    c.paint(pts('24,44'), P['t2'])
    neck(c, S, 21, 27, 36, 39)
    # hog krage
    c.paint(pts('19,38 20,38 19,39 20,39 21,39 28,38 29,38 27,39 28,39 29,39'), P['wh'])
    c.paint(pts('19,40 29,40'), P['w_'])
    draw_head(c, hm, S)
    ear(c, 13, 22, S)
    f = dict(skin=S, fx=25, ey=21, lx=18, rx=26, iris=P['l1'], brow=P['n1'], nose='long', eyes='smug', lip=hx('8a3b3a'),
             mouths=dict(neutral='smirk', happy='happy_c', nervous='grimace'), my=33, browo=dict(neutral=(0, -2), blink=(0, -2), talk=(0, -1)),
             sweat=(34, 14), blush=False)
    face(c, f, ex)
    c.paint(pts('18,27 19,27'), S['hi'], S['line'])
    # mustasch: tunn med uppvridna spetsar
    mu = spans(30, [[(21, 24), (26, 29)], [(19, 22), (28, 31)]]) | pts('18,30 17,29 32,30 33,29')
    c.paint(mu, P['n1'])
    c.paint(pts('22,30 27,30'), P['n3'])
    # polisonger
    c.fill(spans(14, [(14, 16), (14, 16), (14, 15), (14, 15), (14, 15), (14, 15), (15, 15)]), K, lit=1, sh=0)
    c.fill(spans(14, [(31, 33), (32, 33), (32, 33), (32, 33), (32, 32)]), K, lit=0, sh=1)
    # monokel
    ring = ["..gggg..", ".g....g.", "g......g", "g......g", "g......G", ".g....G.", "..gGGG.."]
    gl = dict(g=P['g2'], G=P['g3'])
    if ex == 'shock':
        # monokeln har ramlat ur och dinglar i kedjan
        c.paint(pts('31,36 32,37 33,39 34,41'), P['g3'])
        c.stamp(31, 41, ["..gggg.", ".gbbWg.", "gbbbbBg", "gbbbBBG", ".gBBBG.", "..GGG.."], dict(g=P['g2'], G=P['g3'], b=P['b0'], B=P['b1'], W=P['wh']))
    else:
        c.stamp(25, 19, ring, gl)
        c.paint(pts('27,20 28,20'), P['g0'])
        c.paint(pts('33,25 34,27 34,29 35,31 34,33 33,35 32,37 31,39'), P['g3'])
        c.paint(pts('33,26 34,28 35,30 34,32'), P['g2'])
    # kapp med guldknopp + handskad hand
    c.paint(rect(5, 33, 6, 47), P['n2'])
    c.paint(rect(5, 33, 5, 47), P['n3'])
    c.fill(rect(4, 29, 7, 32) | rect(5, 28, 6, 33) | rect(3, 30, 8, 31), M['gold'], lit=1, sh=1)
    c.px(4, 29, P['wh'])
    c.fill(rect(2, 45, 9, 47), PL, lit=1, sh=1)
    glove = spans(38, [(4, 8), (3, 8), (3, 9), (3, 9), (3, 9), (3, 8), (4, 8)])
    c.fill(glove, M['linen'], lit=1, sh=1)
    c.paint(pts('4,40 5,40 6,40 4,42 5,42 6,42'), P['w_'])
    c.paint(pts('7,38 8,38 8,39'), P['wh'])
    # cylinderhatt
    crown = spans(1, [(14, 34), (14, 34), (15, 33), (15, 33), (15, 33), (15, 33), (15, 33), (15, 33), (15, 33), (15, 33), (15, 33)])
    c.fill(crown, K, lit=0, sh=2)
    c.paint(rect(17, 2, 17, 8), P['f0'])
    c.paint(rect(18, 2, 18, 8), P['n3'])
    c.paint(spans(1, [(15, 33)]), P['n3'])
    c.paint(rect(15, 9, 33, 11), PL[1])
    c.paint(rect(15, 9, 33, 9), PL[0])
    c.paint(rect(30, 9, 33, 11), PL[2])
    c.paint(pts('20,9 20,10 20,11 21,10'), P['g2'])
    brim = spans(11, [[(9, 10), (38, 39)], (9, 39), (10, 38)])
    c.fill(brim, K, lit=0, sh=1)
    c.paint(spans(12, [(11, 30)]), P['n3'])
    c.paint(pts('9,11 10,11'), P['f0'])
    c.cast(brim, hm, S['sh'], dy=2)
    c.cast(brim, hm, S['deep'], dy=1)
    return c


def you(ex):
    c = Cv()
    S = SKIN_PALE
    HR = (P['w0'], P['w1'], P['w2'])
    GN = M['green']
    cx = 24
    hm = head(cx, 12, 22, 23, chinw=9, n=2.5)
    # nackhar
    c.fill(spans(16, [(11, 36)] * 6 + [(12, 35)] * 3 + [(13, 34)] * 2), HR, lit=1, sh=1)
    # rock
    body = bust(cx, 16, 37, drop=5, neck=6)
    c.fill(body, GN, lit=1, sh=2)
    c.paint(pts('10,42 9,44 9,46 39,43 39,45'), GN[2])
    # uppvikt krage
    c.fill(spans(36, [[(16, 19), (29, 32)], [(15, 20), (28, 33)], [(15, 21), (27, 33)], [(16, 22), (26, 32)], [(18, 22), (26, 30)]]), (P['gr0'], P['gr0'], GN[1]), lit=0, sh=1)
    c.paint(pts('22,41 22,42 23,43 26,41 26,42 25,43'), GN[2])
    # skjorta + slips
    c.paint(spans(38, [(22, 26), (22, 26), (23, 25), (23, 25), (24, 24)]), P['wh'])
    c.paint(pts('24,40 24,41 24,42'), P['r2'])
    # knappar
    for (x, y) in ((21, 45), (27, 45)):
        c.px(x, y, P['g2'])
        c.px(x, y + 1, P['g3'])
    c.paint(line(24, 43, 24, 47), GN[2])
    neck(c, S, 21, 27, 33, 38)
    draw_head(c, hm, S)
    ear(c, 11, 22, S)
    ear(c, 35, 23, S, 'r')
    f = dict(skin=S, fx=25, ey=22, iris=P['w2'], brow=P['w2'], nose='button', eyes='big', lip=hx('a3483f'),
             mouths=dict(neutral='smile', talk='talk'), browo=dict(neutral=(0, -1), blink=(0, -1)), sweat=(36, 15), my=30)
    face(c, f, ex)
    c.paint(pts('17,28 18,28'), S['hi'], S['line'])
    # lugg under mossan
    fr = spans(14, [(13, 34), (12, 35), [(12, 20), (24, 27), (31, 35)], [(11, 17), (25, 26), (33, 35)], [(11, 15), (34, 36)], [(11, 14), (35, 36)],
                    [(11, 13), (35, 36)], [(12, 13)], [(12, 12)]])
    c.fill(fr, HR, lit=1, sh=1)
    c.cast(fr, hm, S['sh'], dy=1)
    c.paint(pts('13,16 14,15 15,15 12,18 12,19 18,15 25,15'), hx('e0b077'))
    # mossa
    crown = ell(23.5, 9.5, 13, 6.5) & rect(0, 0, 47, 13)
    c.fill(crown, GN, lit=2, sh=2)
    c.paint(pts('13,7 14,6 15,5 16,5 17,4 18,4 20,4 12,9'), hx('86bd6a'))
    c.paint(line(24, 3, 24, 5) | pts('23,3 25,3'), GN[2])
    band = spans(12, [(11, 36), (11, 36)])
    c.paint(band, P['t3'])
    c.paint(spans(12, [(11, 30)]), P['gr1'])
    # skarm at hoger
    peak = spans(13, [(17, 38), (19, 40), (22, 40), (27, 39)])
    c.fill(peak, (P['t3'], P['t3'], P['n2']), lit=0, sh=1)
    c.paint(spans(13, [(18, 36)]), P['t2'])
    c.cast(peak, hm, S['sh'], dy=2)
    # massingsmarke: liten fjaderpenna
    c.paint(pts('25,9 26,8 27,7 24,10'), P['g2'])
    c.paint(pts('27,8 28,7 28,6'), P['g0'])
    # forstoringsglas i handen
    lens = ell(39.5, 35.5, 4.6, 4.6)
    c.paint(lens, P['g2'])
    c.paint(edge(lens, 'rd'), P['g3'])
    c.paint(edge(lens, 'lu'), P['g1'])
    inner = ell(39.5, 35.5, 3.2, 3.2)
    c.paint(inner, P['b0'])
    c.paint(pts('38,33 37,34 38,34'), P['wh'])
    c.paint(pts('41,37 42,36 41,38 40,38'), P['b1'])
    c.paint(line(37, 40, 35, 44) | line(38, 40, 36, 44), P['w2'])
    c.paint(line(37, 40, 35, 44), P['w1'])
    hand = spans(42, [(33, 37), (32, 38), (32, 38), (32, 38), (33, 37), (33, 36)])
    c.fill(hand, (S['hi'], S['base'], S['sh']), lit=1, sh=1, ol=S['line'])
    c.paint(pts('33,44 34,44 35,44 36,44 33,46 34,46 35,46'), S['sh'], S['line'])
    return c


CHARS = dict(you=you, ada=ada, bertil=bertil, corvin=corvin)
