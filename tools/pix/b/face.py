# -*- coding: utf-8 -*-
"""Gemensam ansiktsgrund: ogon, ogonbryn, nasa och mun per uttryck.
Varje figur valjer stil och placering och ritar sina sardrag sjalv."""
from eng import *

EXPR = ['neutral', 'blink', 'talk', 'nervous', 'shock', 'happy']

# ogon: stil -> uttryck -> (vanster, hoger, dy). Vanster ankras i lx-1, hoger i rx.
# L frans  W vitt  w skuggat vitt  I iris  i ljus iris  P pupill  H glans  s/d hudskugga  k hud
EYES = {
    'round': {
        'neutral': ([".LLLLL", "LwHPIw", ".WIPIW", "..sss."],
                    ["LLLLL.", "wHPIwL", "WIPIW.", ".sss.."], 0),
        'blink': (["......", "......", "LLLLLL", "L....."],
                  ["......", "......", "LLLLLL", ".....L"], 0),
        'nervous': ([".LLLLL", "LwwHPI", ".WWIPI", "..sss."],
                    ["LLLLL.", "wwHPIL", "WWIPI.", ".sss.."], 0),
        'shock': ([".LLLLL", "LWWWWW", ".WWPWW", ".WWWWW", "..sss."],
                  ["LLLLL.", "WWWWWL", "WWPWW.", "WWWWW.", ".sss.."], -1),
        'happy': (["......", "..LLL.", ".L...L", "......"],
                  ["......", ".LLL..", "L...L.", "......"], 0),
    },
    # sma vanliga ogon (aldre herrar)
    'small': {
        'neutral': ([".LLLLL", "LWHPIW", "..sss."],
                    ["LLLLL.", "WHPIWL", ".sss.."], 0),
        'blink': (["......", "LLLLLL", "L....."],
                  ["......", "LLLLLL", ".....L"], 0),
        'nervous': ([".LLLLL", "LWWHPI", "..sss."],
                    ["LLLLL.", "WWHPIL", ".sss.."], 0),
        'shock': ([".LLLL.", "LWWWWL", "LWPPWL", ".WWWW.", "..ss.."],
                  [".LLLL.", "LWWWWL", "LWPPWL", ".WWWW.", "..ss.."], -1),
        'happy': (["......", ".LLLL.", "L....L"],
                  ["......", ".LLLL.", "L....L"], 0),
    },
    # halvslutna, overlagsna
    'smug': {
        'neutral': ([".dddd.", "LLLLLL", ".wHPIw", "..sss."],
                    [".dddd.", "LLLLLL", "wHPIw.", ".sss.."], 0),
        'blink': (["......", "......", "LLLLLL", "L....."],
                  ["......", "......", "LLLLLL", ".....L"], 0),
        'nervous': ([".LLLLL", "LwwHPI", ".WWIPI", "..sss."],
                    ["LLLLL.", "wwHPIL", "WWIPI.", ".sss.."], 0),
        'shock': ([".LLLLL", "LWWWWW", ".WWPWW", ".WWWWW", "..sss."],
                  ["LLLLL.", "WWWWWL", "WWPWW.", "WWWWW.", ".sss.."], -1),
        'happy': (["......", "..LLL.", ".L...L", "......"],
                  ["......", ".LLL..", "L...L.", "......"], 0),
    },
    # stora nyfikna (unga)
    'big': {
        'neutral': ([".LLLLL", "LwHPIw", "LWIPIW", ".WIIiW", "..sss."],
                    ["LLLLL.", "wHPIwL", "WIPIWL", "WIIiW.", ".sss.."], -1),
        'blink': (["......", "......", "......", "LLLLLL", "L....."],
                  ["......", "......", "......", "LLLLLL", ".....L"], -1),
        'nervous': ([".LLLLL", "LwwHPI", "LWWIPI", ".WWIIi", "..sss."],
                    ["LLLLL.", "wwHPIL", "WWIPIL", "WWIIi.", ".sss.."], -1),
        'shock': ([".LLLLL", "LWWWWW", "LWWPWW", "LWWWWW", ".WWWWW", "..sss."],
                  ["LLLLL.", "WWWWWL", "WWPWWL", "WWWWWL", "WWWWW.", ".sss.."], -2),
        'happy': (["......", "......", "..LLL.", ".L...L", "......"],
                  ["......", "......", ".LLL..", "L...L.", "......"], -1),
    },
    # somniga, tunga ogonlock
    'sleepy': {
        'neutral': ([".ssss.", "LLLLLL", "LwPPIw", "..sss."],
                    [".ssss.", "LLLLLL", "wPPIwL", ".sss.."], 0),
        'blink': (["......", ".ssss.", "LLLLLL", "......"],
                  ["......", ".ssss.", "LLLLLL", "......"], 0),
        'nervous': ([".LLLLL", "LwwHPI", ".WWIPI", "..sss."],
                    ["LLLLL.", "wwHPIL", "WWIPI.", ".sss.."], 0),
        'shock': ([".LLLLL", "LWWWWW", ".WWPWW", ".WWWWW", "..sss."],
                  ["LLLLL.", "WWWWWL", "WWPWW.", "WWWWW.", ".sss.."], -1),
        'happy': (["......", "..LLL.", ".L...L", "......"],
                  ["......", ".LLL..", "L...L.", "......"], 0),
    },
}

# ogonbryn (vanster, hoger, dy rel ey). B bryn
BROWS = {
    'neutral': ([".BBBB.", "B....."], [".BBBB.", ".....B"], -3),
    'blink': ([".BBBB.", "B....."], [".BBBB.", ".....B"], -3),
    'talk': ([".BBBB.", "B....."], [".BBBB.", ".....B"], -4),
    'nervous': (["....BB", ".BBB..", "B....."], ["BB....", "..BBB.", ".....B"], -5),
    'shock': ([".BBBB.", "B....B"], [".BBBB.", "B....B"], -6),
    'happy': ([".BBBB.", "B....."], [".BBBB.", ".....B"], -4),
}
BROWS_BUSHY = {
    'neutral': ([".BBBBB", "BBBBBB"], ["BBBBB.", "BBBBBB"], -3),
    'blink': ([".BBBBB", "BBBBBB"], ["BBBBB.", "BBBBBB"], -3),
    'talk': ([".BBBBB", "BBBBBB"], ["BBBBB.", "BBBBBB"], -4),
    'nervous': (["...BBB", "BBBBBB", "BBB..."], ["BBB...", "BBBBBB", "...BBB"], -5),
    'shock': ([".BBBB.", "BBBBBB", "B....B"], [".BBBB.", "BBBBBB", "B....B"], -6),
    'happy': ([".BBBBB", "BBBBBB"], ["BBBBB.", "BBBBBB"], -4),
}

# nasor, ankras i (fx-1, ey+3). h ljus, s skugga, d djup
NOSES = {
    'small': ["..s", "..s", "hkd", ".dd"],
    'button': ["...", "..s", "hkd", ".dd"],
    'snub': ["...", "..s", "hks", "dkd"],
    'long': ["..s", "..s", "..s", "h.s", "hkd", ".dd"],
    'big': ["..s.", "..s.", ".hks", "hkks", "hkkd", ".ddd"],
    'sharp': ["..s", "..s", "..s", "h.s", ".dd"],
}

# munnar, ankras i (fx-3, my). M lapplinje, T tander, R tunga, D morkt, l underlapp
MOUTHS = {
    'soft': [".MMMM.", "..ll.."],
    'smile': ["M....M", ".MMMM.", "..ll.."],
    'smirk': [".....M", ".MMMM.", "..ll.."],
    'flat': [".MMMM."],
    'frown': [".MMMM.", "M....M"],
    'talk': [".MTTM.", ".DRRD.", "..MM.."],
    'talk_s': ["..MM..", ".MDDM.", "..MM.."],
    'shock': ["..MM..", ".MDDM.", ".MDDM.", "..MM.."],
    'happy': ["M....M", "MTTTTM", ".MRRM.", "..MM.."],
    'happy_c': ["M....M", ".MMMM."],
    'wobble': [".M..M.", "M.MM.M"],
    'grimace': ["MMMMMM", "MTMTMT", "MMMMMM"],
    'gap': ["M.....M", "MTTDTTM", ".MMMMM."],
    'gap_talk': [".MTDTM.", ".DRRRD.", "..MMM.."],
    'gap_happy': ["M.....M", "MTTDTTM", ".MRRRM.", "..MMM.."],
    'pursed': ["..MM..", "..RR.."],
    'pursed_o': ["..MM..", ".MDDM.", "..MM.."],
    'full': [".MMMM.", "..RR.."],
    'full_smile': ["M....M", ".MMMM.", "..RR.."],
}

SWEAT = [".b.", ".b.", "bHb", "bbB", ".B."]


def draw_head(c, hm, S, rs=2, bs=1):
    """huvudform med ljus fran vanster: skugga pa hoger sida och under kaken"""
    c.fill(hm, (S['base'], S['base'], S['sh']), lit=0, sh=1, ol=S['line'])
    for (x, y) in hm:
        dr = 0
        while (x + dr + 1, y) in hm and dr < 6:
            dr += 1
        db = 0
        while (x, y + db + 1) in hm and db < 6:
            db += 1
        if dr < rs or db < bs:
            c.px(x, y, S['sh'], S['line'])
        if dr < 1 and db < 5:
            c.px(x, y, S['deep'], S['line'])


def ear(c, x, y, S, side='l'):
    rows = [".kk", "kks", "kds", "kks", ".kk"] if side == 'l' else ["ss.", "sds", "sds", "ss."]
    c.stamp(x, y, rows, {'k': S['base'], 's': S['sh'], 'd': S['deep']}, ol=S['line'])


def face(c, f, ex):
    S = f['skin']
    fx, ey = f['fx'], f['ey']
    lx, rx = f.get('lx', fx - 8), f.get('rx', fx + 2)
    lash = f.get('lash', hx('2a2233'))
    leg = dict(L=lash, W=P['wh'], w=f.get('dimw', hx('d3d9de')), I=f['iris'], i=f.get('iris2', mix(f['iris'], P['wh'], 0.4)),
               P=f.get('pupil', P['n1']), H=P['wh'], s=S['sh'], d=S['deep'], k=S['base'], h=S['hi'])
    ol = S['line']
    style = EYES[f.get('eyes', 'round')]
    key = 'neutral' if ex == 'talk' else ex
    key = f.get('eyemap', {}).get(ex, key)
    L, Rr, dy = style[key]
    eyo = f.get('eyo', {}).get(ex, 0)
    if f.get('lefteye', True):
        c.stamp(lx - 1, ey + dy + eyo, L, leg, ol)
    if f.get('righteye', True):
        c.stamp(rx, ey + dy + eyo, Rr, leg, ol)
    # bryn
    bt = BROWS_BUSHY if f.get('bushy') else BROWS
    bkey = f.get('browmap', {}).get(ex, ex)
    BL, BR, bdy = bt[bkey]
    bl = {'B': f['brow']}
    bo = f.get('browo', {}).get(ex, (0, 0))
    bb = f.get('browy', 0)
    if f.get('brows', True):
        c.stamp(lx - 1, ey + bdy + bb + bo[0], BL, bl, ol)
        c.stamp(rx, ey + bdy + bb + bo[1], BR, bl, ol)
    # nasa
    n = f.get('nose', 'small')
    if n:
        nl = dict(h=S['hi'], s=S['sh'], d=S['deep'], k=f.get('nosecol', S['base']))
        c.stamp(fx - 1 + f.get('nx', 0), ey + 3 + f.get('ny', 0), NOSES[n], nl, ol)
    # mun
    my = f.get('my', ey + 9)
    mm = f.get('mouths', {})
    default = dict(neutral='soft', blink='soft', talk='talk', nervous='wobble', shock='shock', happy='happy')
    if 'neutral' in mm and 'blink' not in mm:
        default['blink'] = mm['neutral']
    mk = mm.get(ex, default[ex])
    if mk:
        ml = dict(M=f.get('lip', hx('8a3b3a')), T=P['wh'], R=P['r1'], D=hx('4a1f2a'), l=S['sh'], k=S['base'])
        rows = MOUTHS[mk]
        c.stamp(fx - 3 + f.get('mx', 0), my, rows, ml, ol)
    for q in f.get('freckles', ()):
        c.px(q[0], q[1], mix(S['sh'], S['deep'], 0.45), ol)
    # rodnad
    bl = f.get('blush', ex == 'happy')
    if bl:
        by = ey + 5
        for q in ((lx, by), (lx + 1, by), (rx + 3, by), (rx + 4, by)):
            c.px(q[0], q[1], S['blush'], ol)
        if f.get('blush') == 2:
            for q in ((lx - 1, by), (lx + 1, by + 1), (lx, by + 1), (rx + 3, by + 1), (rx + 4, by + 1), (rx + 5, by)):
                c.px(q[0], q[1], S['blush'], ol)
    # svettdroppe
    if ex == 'nervous':
        sx, sy = f.get('sweat', (fx + 9, ey - 7))
        c.stamp(sx, sy, SWEAT, dict(b=P['b0'], H=P['wh'], B=P['b1']), ol=P['b3'])
    if ex == 'shock' and f.get('marks', True):
        # sma forskrackelsestreck vid tinningen
        sx, sy = f.get('sweat', (fx + 9, ey - 7))
        for q in ((sx, sy), (sx, sy + 1), (sx + 2, sy + 2), (sx + 3, sy + 1), (sx + 2, sy + 4), (sx + 3, sy + 4)):
            c.px(q[0], q[1], P['wh'], P['n3'])


def bust(cx, sw, top, drop=5, neck=6):
    return poly([(cx - neck, top), (cx + neck, top), (cx + sw - 4, top + 1), (cx + sw - 1, top + 3), (cx + sw, top + drop),
                 (cx + sw + 1, 49), (cx - sw - 1, 49), (cx - sw, top + drop), (cx - sw + 1, top + 3), (cx - sw + 4, top + 1)]) & rect(0, 0, 47, 47)


def neck(c, S, x0, x1, y0, y1):
    m = rect(x0, y0, x1, y1)
    c.paint(m, S['sh'], S['line'])
    c.paint(rect(x0, y0, x1, y0 + 1), S['deep'], S['line'])
    c.paint(rect(x1 - 1, y0, x1, y1), S['deep'], S['line'])
