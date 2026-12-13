# -*- coding: utf-8 -*-
"""Byggdelar som delas av utomhusscenerna: korsvirke, fonster, tak, lyktor, moln."""
from lib import *


def spr(c, x, y, rows, key, flip=False):
    for j, row in enumerate(rows):
        if flip:
            row = row[::-1]
        for i, ch in enumerate(row):
            col = key.get(ch)
            if col is not None:
                c.px(x + i, y + j, col)


def plaster(c, L, x0, y0, x1, y1, top_shadow=3, mat='plaster'):
    def fn(x, y):
        d = y - y0
        sh = 2
        if d < top_shadow or (d < top_shadow + 2 and bay(x, y) < 8):
            sh = 1
        return L.col(mat, x, y, sh)
    c.shade(x0, y0, x1, y1, fn)


def beam_h(c, L, x0, x1, y, t=3, mat='wood'):
    for i in range(t):
        sh = 3 if i == 0 else (1 if i == t - 1 and t > 2 else 2)
        for x in range(x0, x1 + 1):
            c.px(x, y + i, L.col(mat, x, y + i, sh))


def beam_v(c, L, x, y0, y1, t=3, mat='wood'):
    for i in range(t):
        sh = 3 if i == 0 else (1 if i == t - 1 and t > 2 else 2)
        for y in range(y0, y1 + 1):
            c.px(x + i, y, L.col(mat, x + i, y, sh))


def beam_d(c, L, x0, y0, x1, y1, t=3, mat='wood'):
    """Snedstrava: t pixlar bred i x-led."""
    n = abs(y1 - y0)
    for k in range(n + 1):
        y = y0 + (k if y1 >= y0 else -k)
        xf = x0 + (x1 - x0) * k / max(1, n)
        xi = int(round(xf))
        for i in range(t):
            sh = 3 if i == 0 else (1 if i == t - 1 and t > 2 else 2)
            c.px(xi + i, y, L.col(mat, xi + i, y, sh))


def peg(c, x, y):
    c.px(x, y, N0)


def window(c, x, y, w, h, cols=2, rows=2, lit=True, curtains=True, hot=(0.5, 0.72),
           frame=(W3, W4), curt=(R1, R2, R0), sill=F2, dim=False):
    """Fonster med ram (1 px). (x,y) ovre vanstra hornet pa ramen."""
    fa, fb = frame
    c.rect(x, y, x + w - 1, y + h - 1, fb)
    c.hl(x, x + w - 1, y, fa)
    c.vl(x, y, y + h - 1, fa)
    gx0, gy0, gx1, gy1 = x + 1, y + 1, x + w - 2, y + h - 2
    gw, gh = gx1 - gx0 + 1, gy1 - gy0 + 1
    if lit:
        hx = gx0 + gw * hot[0]
        hy = gy0 + gh * hot[1]
        ramp = (G0, G1, G2, G3) if not dim else (G1, G2, G3, G4)
        for yy in range(gy0, gy1 + 1):
            for xx in range(gx0, gx1 + 1):
                dx = (xx + 0.5 - hx) / (gw * 0.62)
                dy = (yy + 0.5 - hy) / (gh * 0.8)
                d = (dx * dx + dy * dy) ** 0.5
                if d < 0.26:
                    col = ramp[0]
                elif d < 0.6 or (d < 0.74 and bay(xx, yy) < 8):
                    col = ramp[1]
                elif d < 1.05 or (d < 1.2 and bay(xx, yy) < 8):
                    col = ramp[2]
                else:
                    col = ramp[3]
                if yy == gy0:
                    col = ramp[3] if col != ramp[1] else ramp[2]
                c.px(xx, yy, col)
        if curtains and gw >= 9:
            cw = max(2, gw // 5)
            for yy in range(gy0, gy1 + 1):
                t = (yy - gy0) / max(1, gh - 1)
                # draperi: brett upptill, hopknutet vid 60 %, lite bredare nedtill
                if t < 0.6:
                    wd = cw - int(round(t / 0.6 * (cw - 1)))
                else:
                    wd = 1 + int(round((t - 0.6) / 0.4 * 1))
                for i in range(wd):
                    c.px(gx0 + i, yy, curt[1] if i == wd - 1 and wd > 1 else curt[0])
                    c.px(gx1 - i, yy, curt[1] if i == 0 and wd > 1 else curt[0])
            c.hl(gx0, gx1, gy0, curt[1])   # kappa
    else:
        c.rect(gx0, gy0, gx1, gy1, N1)
        for yy in range(gy0, gy1 + 1):
            for xx in range(gx0, gx1 + 1):
                k = (xx - gx0) + (yy - gy0)
                if k in (gw // 2, gw // 2 + 1):
                    c.px(xx, yy, N2)
                if k == gw // 2 + 4:
                    c.px(xx, yy, N2)
        c.px(gx0 + 1, gy0 + 1, N3)
        c.px(gx0 + 2, gy0 + 1, F0)
        c.px(gx0 + 1, gy0 + 2, N3)
    mc = fb if lit else N0
    for i in range(1, cols):
        mx = gx0 + int(round(i * (gw + 1) / cols)) - 1
        c.vl(mx, gy0, gy1, mc)
    for j in range(1, rows):
        my = gy0 + int(round(j * (gh + 1) / rows)) - 1
        c.hl(gx0, gx1, my, mc)
    if sill:
        c.hl(x - 1, x + w, y + h, sill)
        c.hl(x - 1, x + w, y + h + 1, N2)
        c.px(x - 1, y + h + 1, None)


def tiles(c, x0, y0, x1, y1, ramp=(N1, L2, L1), mask=None, th=4, tw=6, lit_fn=None, moss=()):
    """Taktegel i rader. ramp=(skugga, kropp, glans). mask(x,y)->bool."""
    sh_c, body, hl_c = ramp
    for y in range(y0, y1 + 1):
        r = (y - y0) // th
        ry = (y - y0) % th
        off = (tw // 2) if (r & 1) else 0
        for x in range(x0, x1 + 1):
            if mask is not None and not mask(x, y):
                continue
            k = (x - x0 + off) // tw
            rx = (x - x0 + off) % tw
            dark = hsh(r, k, 3) % 6 == 0
            col = body
            if ry == th - 1:
                col = sh_c
                if rx in (0, tw - 1):
                    col = body if not dark else sh_c
            elif rx == tw - 1 and ry >= 1:
                col = sh_c
            elif ry == 0 and rx < tw // 2 and not dark:
                col = hl_c if (lit_fn is None or lit_fn(x, y)) else body
            if dark and col == body and ry == 1:
                col = sh_c
            c.px(x, y, col)
    for (mx, my, mw) in moss:
        for i in range(mw):
            c.px(mx + i, my, T3)
            if 0 < i < mw - 1:
                c.px(mx + i, my - 1, GR0 if i % 2 else T3)


def wall_lantern(c, x, y, flame=0, side=1):
    """Vagglykta. (x,y) = glasets ovre vanstra horn (glas 6x8). side=1: armen fran vanster."""
    # arm + kroll
    ax = x - 4 if side == 1 else x + 9
    c.hl(min(ax, x + 2), max(ax, x + 3), y - 5, N0)
    c.vl(ax, y - 5, y + 2, N0)
    c.px(ax + side, y + 2, N0)
    c.px(ax + side, y - 4, N1)
    c.vl(x + 2, y - 5, y - 3, N0)
    c.vl(x + 3, y - 5, y - 3, N0)
    # tak
    c.hl(x + 1, x + 4, y - 3, N1)
    c.hl(x, x + 5, y - 2, N0)
    c.hl(x - 1, x + 6, y - 1, N0)
    c.px(x, y - 2, N3)
    c.px(x + 1, y - 3, N3)
    # glas
    c.rect(x, y, x + 5, y + 7, G2)
    c.rect(x + 1, y + 1, x + 4, y + 6, G1)
    c.vl(x - 1, y, y + 7, N0)
    c.vl(x + 6, y, y + 7, N0)
    # laga
    fl = [((2, 3), (3, 3), (2, 4), (3, 4), (2, 5), (3, 5), (2, 2)),
          ((2, 3), (3, 3), (2, 4), (3, 4), (2, 5), (3, 5), (3, 2), (3, 1)),
          ((2, 4), (3, 4), (2, 5), (3, 5), (2, 3), (3, 3), (1, 4)),
          ((2, 3), (3, 3), (2, 4), (3, 4), (2, 5), (3, 5), (2, 2), (2, 1), (4, 4))][flame % 4]
    for (fx, fy) in fl:
        c.px(x + fx, y + fy, G0)
    c.px(x + 2, y + 5, WH0)
    c.px(x + 3, y + 5, WH0)
    c.hl(x + 2, x + 3, y + 6, G3)
    # botten
    c.hl(x - 1, x + 6, y + 8, N0)
    c.hl(x, x + 5, y + 9, N1)
    c.hl(x + 2, x + 3, y + 10, N0)


def street_lamp(c, x, yb, ht=44, flame=0, post=(N0, N1, N3)):
    """Gatlykta pa stolpe. x = stolpens mitt, yb = markniva. Lyktglasets mitt hamnar pa (x, yb-ht+6)."""
    yt = yb - ht
    # fot
    c.rect(x - 2, yb - 3, x + 2, yb - 1, post[0])
    c.hl(x - 1, x + 1, yb - 4, post[0])
    c.px(x - 2, yb - 3, post[2])
    c.px(x - 1, yb - 4, post[2])
    # stolpe
    c.vl(x, yt + 13, yb - 4, post[0])
    c.vl(x - 1, yt + 13, yb - 4, post[2])
    c.vl(x + 1, yt + 13, yb - 4, post[1])
    for ry in (yb - 12, yt + 16):
        c.hl(x - 2, x + 2, ry, post[0])
    # tvarslaa
    c.hl(x - 4, x + 4, yt + 13, post[0])
    c.px(x - 5, yt + 12, post[0])
    c.px(x + 5, yt + 12, post[0])
    # lykthus
    c.hl(x - 3, x + 3, yt + 12, post[0])
    c.rect(x - 3, yt + 3, x + 3, yt + 11, G2)
    c.rect(x - 2, yt + 4, x + 2, yt + 10, G1)
    c.vl(x - 4, yt + 3, yt + 11, post[0])
    c.vl(x + 4, yt + 3, yt + 11, post[0])
    c.vl(x, yt + 3, yt + 11, G2)
    lamp_flame(c, x, yt + 10, flame)
    # tak
    c.hl(x - 5, x + 5, yt + 2, post[0])
    c.hl(x - 4, x + 4, yt + 1, post[0])
    c.hl(x - 2, x + 2, yt, post[0])
    c.hl(x - 1, x + 1, yt - 1, post[0])
    c.px(x, yt - 2, post[0])
    c.px(x - 3, yt + 1, post[2])
    c.px(x - 2, yt, post[2])


def lamp_flame(c, x, yb, f):
    """Liten laga, botten i (x, yb)."""
    sh = [[(0, 0), (-1, 0), (1, 0), (0, -1), (-1, -1), (1, -1), (0, -2), (0, -3), (0, -4)],
          [(0, 0), (-1, 0), (1, 0), (0, -1), (-1, -1), (1, -1), (0, -2), (1, -2), (1, -3), (1, -4)],
          [(0, 0), (-1, 0), (1, 0), (0, -1), (-1, -1), (1, -1), (0, -2), (-1, -2), (0, -3)],
          [(0, 0), (-1, 0), (1, 0), (0, -1), (-1, -1), (1, -1), (0, -2), (-1, -2), (-1, -3), (0, -4), (0, -5)]][f % 4]
    for dx, dy in sh:
        c.px(x + dx, yb + dy, G0)
    c.px(x, yb, WH0)
    c.px(x, yb - 1, WH0)


def cloud(c, rows, body, rim=None, only=None):
    """rows = [(y, x0, x1)] uppifran. rim farg pa ovankant."""
    cover = set()
    for (y, x0, x1) in rows:
        for x in range(x0, x1 + 1):
            cover.add((x, y))
    for (x, y) in cover:
        if only is not None and c.g(x, y) not in only:
            continue
        col = body
        if rim is not None and (x, y - 1) not in cover:
            col = rim
        c.px(x, y, col)


def moon(c, cx, cy, r=9):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if d <= r + 0.3:
                d2 = ((x - cx + 2.5) ** 2 + (y - cy + 2.5) ** 2) ** 0.5
                col = WH0 if d2 < r * 0.75 else (WH1 if d2 < r * 1.05 or bay(x, y) < 8 else F3)
                c.px(x, y, col)
    for (dx, dy) in ((2, -3), (3, -3), (3, -2), (-3, 2), (-2, 3), (-2, 2), (3, 3), (4, 3), (-1, -5)):
        c.px(cx + dx, cy + dy, F3)


def barrel(c, x, y, w=15, h=20, L=None, lit=1):
    """Tunna. (x,y) ovre vanstra hornet. Ljus fran vanster-ovan."""
    ramp = [(N0, N2, N3, F0), (W4, W3, W2, W1), (W3, W2, W1, W0)][lit]
    hoop = [(N1, N3), (N2, F0), (N3, F1)][lit]
    for yy in range(h):
        t = yy / (h - 1)
        bulge = 1 if (0.18 < t < 0.82) else 0
        xa = x + (1 - bulge)
        xb = x + w - 1 - (1 - bulge)
        for xx in range(xa, xb + 1):
            rel = (xx - xa) / max(1, xb - xa)
            sh = 3 if rel < 0.18 else (2 if rel < 0.6 else 1)
            if (xx - x) % 4 == 3 and sh > 0:
                sh -= 1      # stavskarvar
            c.px(xx, y + yy, ramp[sh])
        if yy in (2, 3, h - 4, h - 3) or (h >= 18 and yy == h // 2):
            for xx in range(xa, xb + 1):
                rel = (xx - xa) / max(1, xb - xa)
                c.px(xx, y + yy, hoop[1] if rel < 0.25 else hoop[0])
        c.px(xa - 1, y + yy, N0) if bulge else None
        c.px(xb + 1, y + yy, N0) if bulge else None
    # lock (ellips uppifran)
    c.hl(x + 2, x + w - 3, y - 1, ramp[3])
    c.hl(x + 1, x + w - 2, y, ramp[2])
    c.hl(x + 3, x + w - 4, y, ramp[3])
    c.hl(x + 1, x + w - 2, y + h, N0)


def crate(c, x, y, w=16, h=13, lit=1):
    ramp = [(N0, N2, N3, F0), (W4, W3, W2, W1), (W3, W2, W1, W0)][lit]
    c.rect(x, y, x + w - 1, y + h - 1, ramp[2])
    c.rect(x, y, x + w - 1, y, ramp[3])
    c.rect(x, y + h - 1, x + w - 1, y + h - 1, ramp[0])
    c.vl(x, y, y + h - 1, ramp[3])
    c.vl(x + w - 1, y, y + h - 1, ramp[0])
    for yy in range(y + 3, y + h - 2, 3):
        c.hl(x + 2, x + w - 3, yy, ramp[1])
    c.vl(x + 2, y + 1, y + h - 2, ramp[1])
    c.vl(x + w - 3, y + 1, y + h - 2, ramp[1])
    c.px(x + 1, y + 1, ramp[0])
    c.px(x + w - 2, y + 1, ramp[0])
    c.px(x + 1, y + h - 2, ramp[0])
    c.px(x + w - 2, y + h - 2, ramp[0])
