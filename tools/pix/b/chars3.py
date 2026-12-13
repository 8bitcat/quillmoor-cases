# -*- coding: utf-8 -*-
"""Portratt: ivo, juno, mayor, rook, sable."""
from eng import *
from face import *
import math


def ivo(ex):
    c = Cv()
    S = SKIN_ROSY
    BR = M['brown']
    BL = M['blue']
    cx = 24
    hm = head(cx, 14, 25, 22, chinw=14, n=2.8)
    # nackhar
    c.fill(spans(15, [(11, 37)] * 7), BR, lit=1, sh=1)
    # uniform
    body = bust(cx, 19, 38, drop=5, neck=8)
    c.fill(body, BL, lit=1, sh=2)
    c.paint(pts('6,44 5,46 7,42'), P['b3'])
    c.paint(pts('24,42 24,45'), P['g1'])
    c.paint(pts('24,43 24,46'), P['g3'])
    # stankrage med rod passpoal
    c.fill(spans(36, [(18, 30), (17, 31), (17, 31)]), BL, lit=1, sh=1)
    c.paint(spans(38, [(17, 31)]), P['r2'])
    c.paint(pts('24,36 24,37'), P['b3'])
    # vaskrem tvars over brostet
    for k, col in ((0, P['w0']), (1, P['w1']), (2, P['w2'])):
        c.paint(line(11 + k, 39, 27 + k, 47), col, only=body)
    # stor axelvaska
    bag = spans(39, [(33, 45), (32, 46), (31, 46), (31, 46), (31, 46), (31, 46), (31, 46), (31, 46), (31, 46)])
    c.fill(bag, M['leather'], lit=1, sh=1)
    c.paint(spans(43, [(31, 46)]), P['w2'])
    c.paint(spans(44, [(32, 45)]), P['w0'])
    c.paint(pts('38,43 39,43 38,44 39,44 38,45 39,45'), P['g2'])
    c.paint(pts('39,44 39,45'), P['g3'])
    # brev som sticker upp
    c.fill(spans(34, [(35, 42), (35, 42), (35, 42), (35, 42), (35, 42)]), M['white'], lit=1, sh=1)
    c.paint(pts('36,35 37,36 38,37 39,36 40,35'), P['f3'])
    c.paint(pts('38,36'), P['r2'])
    neck(c, S, 20, 28, 34, 37)
    draw_head(c, hm, S)
    ear(c, 10, 24, S)
    f = dict(skin=S, fx=25, ey=24, iris=P['t2'], brow=BR[2], nose='button', lip=hx('a3483f'), my=33, blush=True,
             mouths=dict(neutral='smile', nervous='wobble'), sweat=(38, 17))
    face(c, f, ex)
    c.paint(pts('18,29 19,29'), S['hi'], S['line'])
    # mustasch
    mo = spans(30, [[(20, 23), (27, 30)], (18, 32), [(17, 23), (27, 33)], [(17, 19), (31, 33)]])
    c.fill(mo, BR, lit=1, sh=1)
    c.paint(pts('20,31 21,31 22,30 28,31'), hx('a87248'))
    # har vid tinningarna
    c.fill(spans(13, [[(11, 13), (36, 37)]] * 3 + [[(11, 12), (37, 37)]] * 4 + [[(11, 11)]] * 2), BR, lit=1, sh=1)
    # uniformsmossa
    crown = spans(3, [(15, 34), (14, 35), (14, 35), (13, 35), (13, 36), (13, 36), (12, 36), (12, 37), (12, 37)])
    c.fill(crown, BL, lit=1, sh=2)
    c.paint(spans(3, [(16, 30)]), P['b0'])
    c.paint(spans(10, [(12, 37), (12, 37)]), P['r2'])
    c.paint(spans(11, [(12, 37)]), P['r3'])
    c.paint(pts('34,10 35,10 36,10 37,10'), P['r3'])
    # massingsmarke: posthorn
    c.stamp(22, 5, [".ggg.", "gGgg.", "gg.gg", ".gggd"], dict(g=P['g2'], G=P['g0'], d=P['g3']))
    peak = spans(12, [(12, 38), (13, 39), (16, 38), (21, 36)])
    c.fill(peak, (P['n3'], P['n2'], P['n1']), lit=1, sh=1)
    c.paint(pts('15,13 16,13 17,13 18,13 19,13'), P['f0'])
    c.cast(peak, hm, S['sh'], dy=2)
    return c


def juno(ex):
    c = Cv()
    S = SKIN_PALE
    K = M['black']
    cx = 24
    hm = head(cx, 19, 22, 20, chinw=10, n=2.6)
    # tidningsbunt under armen
    c.fill(rect(3, 39, 11, 47), M['white'], lit=1, sh=1)
    c.paint(pts('4,41 5,41 6,41 7,41 8,41 4,43 5,43 6,43 8,43 9,43 4,45 5,45 7,45 8,45 9,45'), P['f2'])
    c.paint(rect(3, 39, 11, 39), P['wh'])
    # nackhar
    c.fill(spans(19, [(11, 37)] * 8), K, lit=1, sh=1)
    # jacka med lappar
    body = bust(cx, 14, 40, drop=3, neck=5)
    c.fill(body, M['stone'], lit=1, sh=2)
    c.paint(line(24, 43, 24, 47), P['f0'])
    c.fill(rect(13, 43, 17, 46), M['wine'], lit=1, sh=1)
    c.paint(pts('13,42 15,42 17,42 12,44 12,46 18,44 18,46'), P['p0'])
    c.fill(rect(30, 44, 33, 47), M['teal'], lit=1, sh=1)
    c.paint(pts('29,45 29,47 31,43 33,43 34,45'), P['p0'])
    # gul halsduk
    c.fill(spans(38, [(18, 30), (17, 31), (18, 30), (21, 24), (21, 24), (22, 24)]), M['yellow'], lit=1, sh=1)
    draw_head(c, hm, S)
    ear(c, 10, 27, S)
    ear(c, 36, 28, S, 'r')
    f = dict(skin=S, fx=25, ey=27, iris=P['b3'], brow=P['n1'], nose='button', ny=-1, eyes='big', lip=hx('8a3b3a'), my=34, mx=0,
             mouths=dict(neutral='gap', talk='gap_talk', happy='gap_happy', nervous='grimace'), sweat=(38, 22),
             freckles=((19, 32), (21, 33), (29, 32), (31, 33), (24, 31)))
    face(c, f, ex)
    c.paint(pts('18,33 19,33'), S['hi'], S['line'])
    # svart rufs som sticker fram under kepsen
    tufts = pts('14,20 15,20 16,20 15,21 16,21 16,22 19,20 20,20 21,20 20,21 21,22 26,20 27,20 28,20 27,21 31,20 32,20 33,20 32,21 33,21 33,22 34,20 34,21')
    tufts |= spans(19, [[(11, 14), (35, 38)], [(10, 13), (35, 38)], [(11, 13), (36, 39)], [(10, 12), (36, 38)], [(11, 13), (37, 39)], [(11, 12), (37, 38)], [(10, 12), (38, 38)], [(12, 12)]])
    c.fill(tufts, K, lit=1, sh=0)
    c.cast(tufts, hm, S['sh'], dy=1)
    # for stor keps, pa sned
    TW = M['tweed']
    cap = spans(6, [(18, 30), (15, 33), (12, 35), (10, 37), (9, 38), (8, 39), (8, 40), (7, 40), (7, 40), (7, 40), (7, 40), (8, 40), (8, 40), (9, 39)])
    c.fill(cap, TW, lit=2, sh=2)
    for (x, y) in cap:
        if x % 6 == 2 and (x - 1, y) in cap and (x + 2, y) in cap:
            c.px(x, y, P['p4'])
        if y % 5 == 0 and (x - 1, y) in cap and (x + 2, y) in cap and (x, y + 2) in cap:
            c.px(x, y, P['p4'] if x % 6 != 2 else P['r2'])
    c.paint(pts('23,6 24,6 25,6'), P['p4'])
    c.paint(pts('12,10 11,12 13,9 15,8 16,7'), P['p1'])
    peak = spans(19, [(4, 30), (3, 27), (3, 23), (5, 18)])
    c.fill(peak, (P['p3'], P['p4'], P['w4']), lit=1, sh=1)
    c.cast(cap | peak, hm, S['sh'], dy=2)
    return c


def mayor(ex):
    c = Cv()
    S = SKIN_ROSY
    L = M['lila']
    SV = M['silver']
    cx = 24
    hm = head(cx, 19, 22, 19, chinw=12, n=2.7)
    # fjadrar: vit strutsplym at vanster, teal plym i bage at hoger, guld i mitten
    fe1 = poly([(25, 12), (23, 6), (18, 2), (11, 1), (5, 3), (3, 7), (6, 6), (10, 5), (15, 6), (19, 9), (20, 13)])
    c.fill(fe1, M['white'], lit=1, sh=1)
    c.paint(line(23, 12, 18, 5) | line(18, 5, 11, 3) | line(11, 3, 5, 5), P['f2'])
    c.paint(pts('20,4 16,3 13,2 8,3 21,8 14,5 9,5 4,6'), P['f3'])
    fe2 = poly([(28, 12), (30, 5), (35, 1), (42, 1), (46, 4), (46, 9), (43, 6), (39, 5), (36, 8), (34, 13)])
    c.fill(fe2, M['teal'], lit=1, sh=1)
    c.paint(line(30, 12, 34, 5) | line(34, 5, 40, 3) | line(40, 3, 45, 6), P['t3'])
    c.paint(pts('32,5 35,3 38,2 42,2 44,4 37,6 33,9'), P['t0'])
    fe3 = poly([(26, 11), (25, 4), (28, 0), (30, 4), (29, 11)])
    c.fill(fe3 & rect(0, 1, 47, 47), M['gold'], lit=1, sh=1)
    c.paint(line(27, 10, 27, 3), P['g4'])
    # silvervita harrullar
    for (x, y) in ((11.5, 27), (36.5, 27)):
        m = ell(x, y, 3.6, 4.2)
        c.fill(m, SV, lit=1, sh=1)
        c.paint({(int(x) - 1, int(y) - 1), (int(x), int(y) - 2), (int(x) + 1, int(y) - 1), (int(x) + 1, int(y)), (int(x), int(y) + 1)}, P['f2'])
    # drakt
    body = bust(cx, 16, 39, drop=4, neck=7)
    c.fill(body, L, lit=1, sh=2)
    c.paint(line(18, 40, 22, 47) | line(30, 40, 26, 47), L[2])
    c.paint(poly([(21, 39), (27, 39), (24, 44)]), P['wh'])
    # ambetskedja
    for i, (x, y) in enumerate(line(11, 41, 23, 46) | line(37, 41, 25, 46)):
        c.px(x, y, P['g2'] if (x % 2 == 0) else P['g0'])
        c.px(x, y + 1, P['g3'] if (x % 2 == 0) else P['g2'])
    c.stamp(22, 44, [".ggg.", "gGtgd", "ggtdd", ".gdd."], dict(g=P['g2'], G=P['g0'], d=P['g3'], t=P['t1']))
    neck(c, S, 21, 27, 36, 39)
    # parlhalsband
    for (x, y) in ((19, 38), (21, 39), (23, 40), (25, 40), (27, 39), (29, 38)):
        c.px(x, y, P['wh'])
        c.px(x, y + 1, P['f3'])
    draw_head(c, hm, S)
    f = dict(skin=S, fx=25, ey=26, iris=P['b2'], brow=P['f1'], nose='button', ny=-1, eyes='smug', lip=P['r2'], my=33,
             mouths=dict(neutral='pursed', blink='pursed', talk='pursed_o', nervous='grimace', happy='happy_c'),
             sweat=(38, 22), blush=True, browo=dict(neutral=(-1, -1), blink=(-1, -1)))
    face(c, f, ex)
    if ex in ('neutral', 'talk'):
        c.paint(pts('18,26 19,26 20,26 21,26 28,26 29,26 30,26 31,26'), P['l0'], S['line'])
    c.paint(pts('30,32'), P['w3'], S['line'])
    c.paint(pts('20,36 21,37 28,37 29,36'), S['sh'], S['line'])
    # parlorhangen
    c.paint(pts('12,31 37,31'), P['wh'])
    c.paint(pts('12,32 37,32'), P['f3'])
    # handskad hand, fint lyft
    hand = [".w.....", ".w.ww..", ".wwwww.", "wwwwwws", "wwwwwss", ".wwwss.", ".lllll.", ".wwwws.", ".wwwws."]
    c.stamp(35, 39, hand, dict(w=P['wh'], s=P['f3'], l=P['l0']))
    c.paint(pts('38,41 38,42 40,42'), P['w_'])
    # enorm hatt
    brim = ell(24, 17.5, 22.2, 4.3)
    c.fill(brim, L, lit=1, sh=1)
    c.paint({q for q in brim if q[1] >= 19 and 9 <= q[0] <= 39}, L[2])
    c.paint({q for q in edge(brim, 'u') if q[0] < 22}, hx('c3a8dc'))
    crown = ell(24, 13, 10.5, 6.5) & rect(0, 0, 47, 15)
    c.fill(crown, L, lit=2, sh=2)
    c.paint(pts('16,10 17,9 18,8 19,8 21,8'), hx('c3a8dc'))
    c.paint(spans(13, [(13, 35), (13, 35), (12, 36)]), P['g2'])
    c.paint(spans(15, [(12, 36)]), P['g3'])
    c.paint(spans(13, [(14, 22)]), P['g0'])
    c.stamp(23, 12, [".t.", "tTt", "ttd", ".d."], dict(t=P['t1'], T=P['t0'], d=P['t3']))
    c.cast(brim, hm, S['sh'], dy=1)
    return c


def rook(ex):
    c = Cv()
    S = SKIN_PALE
    K = M['black']
    NV = M['navy']
    cx = 24
    hm = head(cx, 14, 23, 22, chinw=15, n=3)
    body = bust(cx, 19, 38, drop=5, neck=8)
    c.fill(body, NV, lit=1, sh=2)
    c.paint(pts('6,44 5,46 43,44 44,46'), P['n2'])
    # axelklaffar
    c.paint(pts('8,40 9,40 10,39 11,39 12,39 37,39 38,39 39,40 40,40'), P['g2'])
    # knappar + visselpipa i kedja
    for y in (41, 44, 47):
        c.px(24, y, P['g1'])
        c.px(25, y, P['g3'])
    c.paint(pts('26,42 27,43 29,43 30,44 32,44 33,45'), P['f3'])
    c.paint(pts('34,45 35,45 34,46 35,46 36,46'), P['f4'])
    c.paint(pts('36,45'), P['f2'])
    # hog krage med nummer
    c.fill(spans(35, [(18, 30), (17, 31), (17, 31), (17, 31)]), NV, lit=1, sh=1)
    c.paint(pts('19,37 20,37 28,37 29,37'), P['g2'])
    c.paint(line(24, 35, 24, 38), P['n2'])
    draw_head(c, hm, S)
    ear(c, 10, 23, S)
    f = dict(skin=S, fx=25, ey=23, iris=P['w3'], brow=P['n1'], bushy=True, nose='big', eyes='sleepy', lip=hx('8a3b3a'), my=33,
             mouths=dict(neutral='flat', happy='happy_c', talk='talk_s'), sweat=(37, 18), blush=False,
             browo=dict(neutral=(1, 1), blink=(1, 1), talk=(1, 1)))
    face(c, f, ex)
    # pasar under ogonen
    if ex in ('neutral', 'talk', 'blink'):
        c.paint(pts('17,27 18,28 19,28 20,28 28,28 29,28 30,28 31,27'), S['sh'], S['line'])
    # hangande mustasch
    mo = spans(30, [[(20, 23), (27, 30)], (18, 32), [(17, 21), (29, 33)], [(16, 19), (31, 34)], [(16, 18), (32, 34)], [(16, 17), (33, 34)]])
    c.fill(mo, K, lit=1, sh=0)
    c.paint(pts('20,30 21,30 19,31 18,32 17,33 28,30'), P['f0'])
    # hjalm
    dome = ell(24, 11.5, 11.8, 9.5) & rect(0, 0, 47, 14)
    c.fill(dome, NV, lit=2, sh=2)
    c.paint(pts('15,8 16,6 17,5 18,4 19,4 14,10 14,11 20,3'), P['b1'])
    c.paint(line(24, 3, 24, 5), P['n2'])
    rim = spans(15, [(11, 37), (10, 38)])
    c.fill(rim, NV, lit=1, sh=1)
    c.paint(spans(14, [(12, 36)]), P['n2'])
    c.fill(rect(23, 1, 25, 2), M['brass'], lit=1, sh=1)
    # massingsstjarna
    c.stamp(21, 7, ["...g...", "..gGg..", "ggGGggd", ".gGggd.", "..ggd..", ".gd.gd."], dict(g=P['g2'], G=P['g0'], d=P['g3']))
    c.cast(rim, hm, S['sh'], dy=2)
    # hakrem
    c.paint(line(12, 17, 14, 29) | line(36, 17, 34, 29), P['n2'])
    return c


def sable(ex):
    c = Cv()
    S = SKIN_DARK
    K = M['black']
    cx = 24
    hm = head(cx, 10, 20, 25, chinw=7, n=2.3)
    # har: hog rundad uppsattning
    puff = ell(24, 11, 11, 8)
    for k in range(12):
        a = math.pi * (0.95 + 1.1 * k / 11)
        puff |= ell(24 + 10.5 * math.cos(a), 11.5 + 7.5 * math.sin(a), 3.1, 3.1)
    puff = {q for q in puff if q[1] >= 1}
    back = puff | spans(14, [(12, 36)] * 9)
    c.fill(back, K, lit=1, sh=1)
    # sjal
    body = bust(cx, 17, 38, drop=5, neck=6)
    c.fill(body, M['wine'], lit=1, sh=2)
    c.paint(poly([(20, 38), (28, 38), (24, 45)]), P['t3'])
    c.paint(poly([(22, 38), (26, 38), (24, 42)]), P['t2'])
    for (x, y) in line(19, 38, 24, 46) | line(29, 38, 24, 46):
        c.px(x, y, P['g2'] if y % 2 == 0 else P['g3'])
    c.paint(pts('10,42 11,44 12,46 14,43 15,45 37,42 36,44 35,46 33,43 32,45'), hx('521c2a'))
    c.paint(pts('9,43 13,41 16,43 38,43 34,41 31,43'), P['g3'])
    c.paint(pts('24,46 24,47 23,47 25,47'), P['g2'])
    neck(c, S, 21, 27, 33, 39)
    draw_head(c, hm, S)
    f = dict(skin=S, fx=25, ey=20, iris=hx('3a2018'), brow=P['n1'], nose='small', lip=hx('7a2f3c'), my=30, lash=P['n0'],
             mouths=dict(neutral='full_smile', blink='full_smile'), sweat=(35, 12), dimw=hx('cfd3d6'))
    face(c, f, ex)
    c.paint(pts('18,26 19,26'), S['hi'], S['line'])
    # har framtill
    front = (puff | {q for q in grow(hm) if q[1] <= 22 and (q[0] <= 14 or q[0] >= 34)}) - spans(13, [(21, 27), (18, 30), (16, 32), (15, 33)]) - {q for q in hm if q[1] >= 17 and 15 <= q[0] <= 33}
    c.fill(front, K, lit=1, sh=1)
    c.paint(pts('13,9 14,8 15,7 12,12 12,13 16,4 17,3 18,3 21,2 22,2 23,2 14,5 26,3 27,2 19,6 20,5 23,6 24,5'), P['f0'])
    c.paint(pts('16,9 17,8 21,9 22,8 33,8 34,9 35,12 36,13 31,3 32,3'), P['n3'])
    # silverslinga
    c.paint(pts('26,12 27,11 27,10 28,9 28,8 29,7 30,6 31,5 32,4 33,4'), P['wh'])
    c.paint(pts('27,12 28,11 28,10 29,9 29,8 30,7 31,6 32,5 33,5 34,5'), P['f3'])
    c.paint(pts('28,12 29,10 30,8 31,7'), P['f1'])
    c.cast(front, hm, S['sh'], dy=1)
    # lasglasogon langt ner pa nasan, i kedja
    gy = 24 if ex != 'shock' else 26
    g = dict(g=P['g2'], G=P['g3'], w=P['wh'])
    c.stamp(17, gy - 1, ["g....g", "gw...G", ".gggG."], g)
    c.stamp(26, gy - 1, ["g....g", "gw...G", ".gggG."], g)
    c.paint({(23, gy - 1), (24, gy - 1), (25, gy - 1)}, P['g2'])
    for i, (x, y) in enumerate(((16, gy), (15, gy + 3), (16, gy + 6), (18, gy + 9), (20, gy + 12),
                                (32, gy), (33, gy + 3), (32, gy + 6), (30, gy + 9), (28, gy + 12))):
        if y < 38:
            c.px(x, y, P['g1'])
    # orhange
    c.paint(pts('14,24'), P['g1'])
    return c


CHARS = dict(ivo=ivo, juno=juno, mayor=mayor, rook=rook, sable=sable)
