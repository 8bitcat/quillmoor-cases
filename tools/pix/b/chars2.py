# -*- coding: utf-8 -*-
"""Portratt: dolly, edmund, fenna, gus, hattie."""
from eng import *
from face import *


def dolly(ex):
    c = Cv()
    S = SKIN_ROSY
    B = M['blonde']
    cx = 24
    hm = head(cx, 16, 25, 21, chinw=14, n=2.8)
    # lockar bakom
    for (x, y, r) in ((11, 22, 3.4), (10.5, 28, 3.4), (12.5, 33, 3), (37, 22, 3.4), (37.5, 28, 3.4), (35.5, 33, 3)):
        c.fill(ell(x, y, r, r), B, lit=1, sh=1)
    # kropp: rod blus, vitt mjoligt forklade
    body = bust(cx, 19, 38, drop=5, neck=8)
    c.fill(body, M['redc'], lit=1, sh=2)
    c.paint(pts('7,44 6,46 41,44 42,46 8,42 40,42'), P['r3'])
    # puffarm: ljus rand
    c.paint(pts('8,41 9,40 10,40 11,39'), P['r0'])
    bib = spans(40, [(17, 31), (16, 32), (15, 33), (15, 33), (15, 33), (15, 33), (15, 33), (15, 33)])
    c.fill(bib, M['linen'], lit=1, sh=1)
    c.paint(line(17, 40, 14, 38) | line(31, 40, 34, 38), P['w_'])
    c.paint(line(18, 40, 15, 38) | line(30, 40, 33, 38), P['wh'])
    # mjolflackar och ficka
    c.paint(pts('18,43 19,43 19,44 28,45 29,45 29,46 30,46'), P['p0'])
    c.paint(spans(45, [(21, 26)]), P['f3'])
    c.paint(pts('21,46 21,47 26,46 26,47'), P['f3'])
    # tradslev i fickan
    c.paint(pts('24,44 24,43 24,42'), P['w1'])
    c.paint(pts('23,41 24,41 25,41 23,40 24,40 25,40'), P['w0'])
    neck(c, S, 20, 28, 35, 39)
    draw_head(c, hm, S)
    f = dict(skin=S, fx=25, ey=25, iris=P['b2'], brow=P['g3'], nose='button', lip=P['r2'], my=33, blush=2,
             mouths=dict(neutral='smile'), sweat=(38, 15))
    face(c, f, ex)
    c.paint(pts('18,30 19,30'), S['hi'], S['line'])
    # mjol pa kinden
    c.paint(pts('31,31 32,31 32,32'), P['wh'], S['line'])
    # lockar framfor oronen
    for (x, y, r) in ((12.5, 21, 2.6), (12, 26, 2.6), (36, 21, 2.6), (36.5, 26, 2.6)):
        m = ell(x, y, r, r)
        c.fill(m, B, lit=1, sh=1)
        c.px(int(x), int(y), P['g3'])
        c.px(int(x) - 1, int(y) - 1, P['g0'])
    # lugglockar under mossan
    for (x, r) in ((16.5, 2.4), (21, 2.6), (26, 2.6), (31, 2.4)):
        m = ell(x, 17.6, r, 2.0)
        c.fill(m, B, lit=1, sh=1)
        c.px(int(x), 17, P['g0'])
    c.cast(ell(16.5, 17.6, 2.4, 2) | ell(21, 17.6, 2.6, 2) | ell(26, 17.6, 2.6, 2) | ell(31, 17.6, 2.4, 2), hm, S['sh'], dy=1)
    # bagarmossa
    W = M['white']
    puff = ell(16.5, 8.5, 6.5, 5.5) | ell(24.5, 7, 8, 5.6) | ell(32.5, 8.5, 6.5, 5.5) | rect(13, 9, 36, 13)
    c.fill(puff, W, lit=2, sh=2)
    c.paint(line(20, 4, 20, 8) | line(21, 9, 21, 12) | line(29, 4, 29, 8) | line(28, 9, 28, 12), P['f3'])
    c.paint(pts('14,10 15,11 34,5 35,6'), P['w_'])
    c.paint(pts('24,3 25,3 26,4 16,5 17,4'), P['wh'])
    band = rect(13, 13, 36, 16)
    c.fill(band, W, lit=1, sh=1)
    c.paint(rect(13, 13, 36, 13), P['f3'])
    c.paint(pts('33,14 34,14 35,14 34,15 35,15'), P['f3'])
    # mjoldamm pa mossan
    c.paint(pts('17,15 18,15'), P['p0'])
    return c


def edmund(ex):
    c = Cv()
    S = SKIN_TAN
    W = M['white']
    cx = 23
    hm = head(cx, 9, 19, 26, chinw=6, n=2.2, crown=0.3)
    SC = (P['r2'], P['p0'])
    SD = (P['r3'], P['p2'])

    def stripes(m, vert=True, k=3, o=0):
        for (x, y) in m:
            i = ((x if vert else y) + o) // k % 2
            dark = (x + 1, y) not in m or (x, y + 1) not in m
            c.px(x, y, SD[i] if dark else SC[i])
    # kavaj
    body = bust(cx, 16, 40, drop=4, neck=7)
    c.fill(body, M['navy'], lit=1, sh=2)
    c.paint(pts('8,44 7,46 38,44 39,46'), P['n2'])
    c.paint(pts('29,45 33,45'), P['g2'])
    c.paint(pts('29,46 33,46'), P['g3'])
    c.paint(line(26, 43, 26, 47), P['n2'])
    draw_head(c, hm, S)
    ear(c, 11, 20, S)
    f = dict(skin=S, fx=24, ey=20, lx=16, rx=25, iris=P['f1'], brow=P['wh'], bushy=True, eyes='small', nose='long',
             lip=hx('7a3a34'), my=31, mouths=dict(neutral='flat', happy='happy_c', talk='talk_s'), sweat=(34, 13), blush=False)
    face(c, f, ex)
    # faror: panna, kinder
    c.paint(pts('18,14 19,14 20,14 21,14 25,14 26,14 27,14 28,14 20,16 21,16 22,16 26,16 27,16'), S['sh'], S['line'])
    c.paint(pts('16,26 17,27 17,28 18,29 31,26 30,27 30,28 29,29'), S['deep'], S['line'])
    c.paint(pts('15,23 32,23'), S['deep'], S['line'])
    # lang randig halsduk: tva varv och en lang anda
    lower = spans(38, [(12, 33), (10, 35), (10, 35), (10, 35), (11, 34)])
    stripes(lower, True, 3, 2)
    upper = spans(34, [(16, 30), (14, 32), (13, 33), (13, 33), (14, 32)])
    stripes(upper, True, 3, 0)
    tail = spans(42, [(13, 20), (13, 20), (13, 20), (13, 20), (13, 20), (13, 20)])
    stripes(tail, False, 2, 0)
    c.paint(pts('13,42 14,42 15,42 16,42 17,42 18,42 19,42 20,42'), P['r3'])
    # vitt har, blast at hoger
    hair = {q for q in grow(hm) if q[1] <= 14} - spans(12, [(18, 27), (17, 29), (16, 30)])
    hair |= poly([(19, 9), (22, 5), (27, 3), (33, 2), (39, 3), (36, 5), (41, 6), (37, 8), (40, 10), (35, 10), (36, 13), (32, 12)])
    hair |= spans(14, [[(13, 14), (32, 34)], [(13, 14), (32, 34)], [(13, 14), (33, 34)], [(13, 14), (33, 33)], [(13, 13)], [(13, 13)]])
    c.fill(hair, W, lit=1, sh=1)
    c.paint(pts('22,7 23,6 24,6 26,5 27,5 30,4 31,4 28,7 29,7 31,6 33,5 30,9 32,9 34,8 20,10 21,9'), P['f3'])
    c.paint(pts('35,4 36,4 38,7 37,10'), P['f2'])
    c.cast(hair, hm, S['sh'], dy=1)
    # lang smal pipa
    bl = dict(e=P['r1'], g=P['g1'], w=P['w4'], W=P['w1'], b=P['w2'], d=P['w3'])
    if ex == 'shock':
        c.paint(line(21, 33, 14, 31), P['w3'])
        c.stamp(10, 26, ["wegw", "Wbbd", "Wbbd", ".bd."], bl)
    else:
        c.paint(line(21, 32, 13, 34), P['w3'])
        c.stamp(9, 30, ["wegw", "Wbbd", "Wbbd", "Wbbd", ".bd."], bl)
    return c


def fenna(ex):
    c = Cv()
    S = SKIN_PALE
    RD = M['red']
    cx = 24
    hm = head(cx, 13, 22, 23, chinw=8, n=2.4)
    # har bakom
    c.fill(spans(14, [(12, 36)] * 8 + [(12, 15)] * 4), RD, lit=1, sh=1)
    # sjal
    body = bust(cx, 17, 37, drop=5, neck=6)
    c.fill(body, M['green'], lit=1, sh=2)
    c.paint(poly([(21, 37), (27, 37), (24, 43)]), P['p0'])
    c.paint(line(20, 37, 24, 44) | line(28, 37, 24, 44), P['gr0'])
    c.paint(line(19, 37, 23, 44) | line(29, 37, 25, 44), P['t3'])
    # sjalknut + monster
    c.fill(rect(22, 43, 26, 46), M['green'], lit=1, sh=1)
    c.paint(pts('10,42 13,44 16,46 11,46 32,42 35,44 38,46 33,46 30,45'), P['t0'])
    c.paint(pts('9,45 8,47 39,45 40,47'), P['t3'])
    neck(c, S, 21, 27, 34, 38)
    draw_head(c, hm, S)
    ear(c, 35, 23, S, 'r')
    f = dict(skin=S, fx=25, ey=22, iris=P['gr1'], brow=RD[2], nose='snub', lip=hx('b04a3f'),
             mouths=dict(neutral='smile'), sweat=(37, 17),
             freckles=((18, 27), (20, 28), (22, 27), (28, 27), (30, 28), (32, 27), (24, 26), (19, 29), (31, 29)))
    face(c, f, ex)
    # lugg
    fr = spans(13, [(14, 34), (13, 35), (12, 35), [(12, 22), (30, 35)], [(12, 18), (33, 35)], [(12, 15), (34, 35)], [(12, 14), (34, 35)],
                    [(12, 13), (35, 35)], [(12, 13)], [(12, 13)], [(12, 13)]])
    c.fill(fr, RD, lit=1, sh=1)
    c.paint(pts('15,15 16,15 17,16 14,17 20,15 21,16'), hx('f7ab6c'))
    c.paint(pts('31,16 32,17 33,18 23,15 24,15'), RD[2])
    c.cast(fr, hm, S['sh'], dy=1)
    # flata over axeln
    for i, y in enumerate(range(24, 44, 4)):
        seg = spans(y, [(9, 13), (8, 14), (8, 14), (9, 13)])
        c.fill(seg, RD, lit=1, sh=1)
        c.paint(pts('%d,%d %d,%d %d,%d' % (10, y + 3, 11, y + 2, 12, y + 1)), RD[2])
        c.px(9, y + 1, hx('f7ab6c'))
    c.paint(rect(9, 43, 13, 44), P['t1'])
    c.paint(rect(9, 44, 13, 44), P['t2'])
    c.fill(spans(45, [(9, 13), (10, 13), (10, 12)]), RD, lit=1, sh=1)
    # stråhatt
    ST = M['straw']
    brim = ell(24, 12.5, 20.5, 3.9)
    c.fill(brim, ST, lit=1, sh=1)
    for x in range(5, 44, 3):
        for y in (11, 14):
            if (x, y) in brim and (x, y + 1) in brim and (x, y - 1) in brim:
                c.px(x, y, hx('d9a54a'))
    c.paint({q for q in edge(brim, 'd') if q[0] > 26}, P['g3'])
    crown = ell(24, 9, 9.8, 6.6) & rect(0, 0, 47, 11)
    c.fill(crown, ST, lit=2, sh=1)
    c.paint(pts('19,4 22,4 25,4 28,4 17,6 20,6 23,6 26,6 29,6 31,6 18,8 21,8'), hx('d9a54a'))
    c.paint(spans(9, [(15, 33), (14, 34)]), P['t2'])
    c.paint(spans(9, [(15, 28)]), P['t1'])
    c.cast(brim, hm, S['sh'], dy=2)
    # blomma i hattbandet
    c.stamp(10, 5, [".pp.p.", "pPpPpp", ".pyyp.", "pPyPpp", ".pp.p."], dict(p=P['r0'], P=P['r1'], y=P['g2']))
    c.paint(pts('9,10 10,11 11,11 16,9 17,10'), P['gr0'])
    # handske med lavendelkvist
    c.paint(line(37, 40, 39, 31), P['gr1'])
    c.paint(pts('36,37 35,36 39,36 40,35 37,34 36,33 40,32 41,31'), P['gr0'])
    c.paint(pts('39,30 40,29 39,28 40,27 38,29 41,28 40,26 39,26'), P['l0'])
    c.paint(pts('40,28 39,27 40,30'), P['l1'])
    gv = [".llll..", "lbdbdb.", "lbdbdbs", "tlbbbbs", "ttbbbss", ".ttbss.", ".cccccc", ".cCCCCc", ".cCCCCc"]
    c.stamp(33, 39, gv, dict(l=P['p0'], b=P['p1'], d=P['p3'], s=P['p2'], t=P['p0'], c=P['w1'], C=P['w2']))
    return c


def gus(ex):
    c = Cv()
    S = SKIN_PALE
    BR = M['brown']
    cx = 23
    hm = head(cx, 11, 19, 25, chinw=7, n=2.2)
    # tandstang over axeln
    pole = line(31, 47, 43, 7) | line(32, 47, 44, 7)
    c.paint(line(32, 47, 44, 7), P['w3'])
    c.paint(line(31, 47, 43, 7), P['w1'])
    c.stamp(41, 1, ["..y..", ".yY..", ".yYy.", "yYrYy", ".grg.", ".ggg.", "..g.."], dict(y=P['g1'], Y=P['g0'], r=P['r1'], g=P['g3']))
    # nackhar
    c.fill(spans(14, [(12, 33)] * 8), BR, lit=1, sh=1)
    # kropp: skjorta, vast
    body = bust(cx, 13, 41, drop=4, neck=5)
    c.fill(body, M['parch'], lit=1, sh=2)
    vest = {q for q in body if 14 <= q[0] <= 32} - poly([(18, 40), (28, 40), (23, 48)])
    c.fill(vest, M['dgrey'], lit=1, sh=1)
    c.paint(pts('21,46 25,46'), P['f3'])
    # halsduk
    c.fill(spans(39, [(19, 27), (19, 27), (20, 26), (22, 24), (22, 25), (22, 25)]), M['redc'], lit=1, sh=1)
    c.paint(pts('22,42 23,43'), P['r3'])
    neck(c, S, 20, 26, 34, 39)
    c.paint(pts('23,37 24,37'), S['base'], S['line'])
    draw_head(c, hm, S)
    ear(c, 10, 21, S)
    c.stamp(32, 21, [".kk", "skk", "sdk", "skk", ".ks"], dict(k=S['base'], s=S['sh'], d=S['deep']), ol=S['line'])
    f = dict(skin=S, fx=24, ey=21, lx=16, rx=25, iris=P['w2'], brow=BR[2], nose='long', lip=hx('8a3b3a'), my=31,
             mouths=dict(neutral='smirk', nervous='grimace'), sweat=(34, 15))
    face(c, f, ex)
    # sot
    soot = mix(S['deep'], P['n3'], 0.55)
    soot2 = mix(S['sh'], P['n3'], 0.35)
    c.paint(pts('29,26 30,26 30,27 16,27 17,28 24,28'), soot, S['line'])
    c.paint(pts('28,26 29,27 31,27 30,28 17,27 16,28 18,28 21,16 22,16'), soot2, S['line'])
    # rufsigt har
    hair = spans(13, [[(12, 15), (31, 33)], [(12, 15), (31, 33)], [(12, 14), (32, 33)], [(12, 14), (32, 34)], [(12, 13), (32, 33)],
                      [(11, 13), (33, 33)], [(12, 13), (33, 34)], [(12, 12)]])
    hair |= pts('17,14 18,14 19,15 23,14 27,14 28,15')
    c.fill(hair, BR, lit=1, sh=1)
    # platt keps
    DG = M['dgrey']
    cap = spans(5, [(18, 30), (15, 32), (13, 33), (12, 34), (11, 34), (10, 34), (9, 34), (9, 34)])
    c.fill(cap, DG, lit=2, sh=1)
    c.paint(line(23, 6, 15, 11) | line(24, 6, 24, 11) | line(25, 6, 31, 11), P['n3'])
    c.paint(pts('16,7 17,6 18,6 14,9 13,10 19,8 20,7'), P['f2'])
    c.paint(pts('23,5 24,5'), P['n3'])
    peak = spans(12, [(6, 30), (5, 26), (6, 22), (8, 17)])
    c.fill(peak, (P['n3'], P['n2'], P['n1']), lit=1, sh=1)
    c.cast(cap | peak, hm, S['sh'], dy=2)
    return c


def hattie(ex):
    c = Cv()
    S = SKIN_PALE
    G = M['greyd']
    cx = 24
    hm = head(cx, 13, 25, 23, chinw=14, n=2.8)
    # fjaderpenna genom knuten
    feather = poly([(33, 9), (35, 5), (39, 2), (45, 1), (46, 3), (44, 6), (40, 9), (36, 11)])
    c.fill(feather, M['white'], lit=1, sh=1)
    c.paint(line(33, 10, 45, 2), P['f2'])
    c.paint(pts('38,4 41,3 40,7 43,5 37,8'), P['f3'])
    c.paint(pts('24,12 25,11 26,11'), P['g3'])
    # knut
    bun = ell(30, 8, 6, 5)
    c.fill(bun, G, lit=2, sh=2)
    c.paint(pts('27,6 28,5 29,5 30,6 31,7 31,8 30,9 29,9'), P['f1'])
    c.paint(pts('26,7 27,8'), P['f4'])
    # kropp
    body = bust(cx, 21, 37, drop=6, neck=9)
    c.fill(body, M['teal'], lit=1, sh=2)
    c.paint(pts('5,44 4,46 43,44 44,46 6,42 42,42'), P['t3'])
    bib = spans(41, [(16, 32), (15, 33), (15, 33), (15, 33), (15, 33), (15, 33), (15, 33)])
    c.fill(bib, M['cream'], lit=1, sh=1)
    c.paint(line(16, 41, 13, 38) | line(17, 41, 14, 38) | line(32, 41, 35, 38) | line(31, 41, 34, 38), P['p0'])
    c.paint(line(18, 41, 15, 38) | line(30, 41, 33, 38), P['p1'])
    # nyckel i bandet
    c.paint(pts('24,43 24,44 24,45 24,46 25,46 25,44'), P['g2'])
    c.paint(pts('23,42 24,42 25,42 23,41 25,41 24,40'), P['g2'])
    c.paint(pts('24,41'), P['p0'])
    neck(c, S, 19, 29, 34, 38)
    # spetskrage
    c.paint(pts('17,37 18,38 19,38 20,39 21,39 22,40 26,40 27,39 28,39 29,38 30,38 31,37 18,37 30,37 23,40 25,40'), P['wh'])
    c.paint(pts('18,39 20,40 22,41 26,41 28,40 30,39'), P['p1'])
    draw_head(c, hm, S)
    f = dict(skin=S, fx=25, ey=23, iris=P['w2'], brow=P['f1'], nose='small', lip=hx('a3483f'), my=32,
             mouths=dict(neutral='smile'), sweat=(39, 18), blush=True)
    face(c, f, ex)
    c.paint(pts('18,29 19,29'), S['hi'], S['line'])
    # skrattrynkor
    c.paint(pts('21,30 20,31 29,30 30,31'), S['sh'], S['line'])
    # har: mittbena, uppsvept
    hair = {q for q in grow(grow(hm)) if q[1] <= 20} - spans(15, [(24, 26), (21, 29), (18, 31), (16, 33), (15, 34), (14, 35)])
    hair |= spans(21, [[(10, 12), (37, 38)], [(10, 12), (37, 38)], [(11, 12), (37, 38)], [(11, 11)]])
    c.fill(hair, G, lit=1, sh=1)
    c.paint(pts('14,15 15,14 16,13 17,13 13,17 12,19 19,13 20,14 21,15 18,15 17,16'), P['f4'])
    c.paint(pts('28,14 29,15 30,16 31,17 33,15 34,17 35,19 36,18 25,13 25,14'), P['f1'])
    c.cast(hair, hm, S['sh'], dy=1)
    # orhangen
    c.paint(pts('11,26 38,26'), P['g2'])
    c.paint(pts('11,27 38,27'), P['g3'])
    return c


CHARS = dict(dolly=dolly, edmund=edmund, fenna=fenna, gus=gus, hattie=hattie)
