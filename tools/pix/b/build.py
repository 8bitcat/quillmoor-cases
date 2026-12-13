# -*- coding: utf-8 -*-
"""Bygger allt i del B: portratt, minifigurer, emotes, manifest och forhandsbilder.
   python build.py [id ...]   (utan argument: allt)"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from eng import hx
from face import EXPR

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
OUT = os.path.join(ROOT, 'assets', 'chars')
PREV = os.path.join(ROOT, 'assets', '_preview')
ORDER = ['you', 'blot', 'ada', 'bertil', 'corvin', 'dolly', 'edmund', 'fenna', 'gus', 'hattie', 'ivo', 'juno',
         'mayor', 'rook', 'sable', 'marlow', 'nell', 'percy']


def registry():
    reg = {}
    for mod in ('chars1', 'chars2', 'chars3', 'chars4'):
        try:
            m = __import__(mod)
        except ImportError:
            continue
        reg.update(m.CHARS)
    return reg


def strip(fn):
    im = Image.new('RGBA', (48 * 6, 48), (0, 0, 0, 0))
    for i, ex in enumerate(EXPR):
        im.paste(fn(ex).image(), (i * 48, 0))
    return im


def sheet(ims, scale, bg=('64798a', 'd4c19a'), pad=2, cols=1):
    w = max(i.width for i in ims) + pad * 2
    h = max(i.height for i in ims) + pad * 2
    rows = (len(ims) + cols - 1) // cols
    out = Image.new('RGBA', (w * cols, h * rows), hx(bg[0]) + (255,))
    for k, im in enumerate(ims):
        r, cc = divmod(k, cols)
        cell = Image.new('RGBA', (w, h), hx(bg[(r + cc) % len(bg)]) + (255,))
        cell.alpha_composite(im, (pad, pad))
        out.paste(cell, (cc * w, r * h))
    return out.resize((out.width * scale, out.height * scale), Image.NEAREST)


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(PREV, exist_ok=True)
    reg = registry()
    want = sys.argv[1:] or [k for k in ORDER if k in reg]
    strips = []
    for k in want:
        im = strip(reg[k])
        im.save(os.path.join(OUT, k + '.png'))
        strips.append(im)
    if sys.argv[1:]:
        name = 'b_work'
        for i in range(0, len(strips), 2):
            sheet(strips[i:i + 2], 6).save(os.path.join(PREV, '%s_%d.png' % (name, i // 2)))
    if not sys.argv[1:]:
        import minis
        ms = []
        man = {'portraits': {}, 'minis': {}}
        for k in ORDER:
            man['portraits'][k] = {'file': 'chars/%s.png' % k, 'fw': 48, 'fh': 48, 'frames': list(EXPR)}
            m = minis.mini_blot() if k == 'blot' else minis.mini(k)
            m.save(os.path.join(OUT, 'mini_%s.png' % k))
            man['minis'][k] = {'file': 'chars/mini_%s.png' % k, 'fw': 20, 'fh': m.height, 'n': 2}
            ms.append(m)
        em = minis.emotes()
        em.save(os.path.join(OUT, 'emotes.png'))
        man['emotes'] = {'file': 'chars/emotes.png', 'fw': 12, 'fh': 12, 'names': list(minis.EMOTES)}
        with open(os.path.join(ROOT, 'assets', 'manifest-b.json'), 'w', encoding='utf-8') as fh:
            json.dump(man, fh, indent=1)
        sheet(ms, 8, cols=6, bg=('4b5d67', 'd4c19a', '262544')).save(os.path.join(PREV, 'b_minis.png'))
        sheet([em], 10, bg=('4b5d67',)).save(os.path.join(PREV, 'b_emotes.png'))
        sheet(strips[2:5] + strips[0:1], 6, cols=1).save(os.path.join(PREV, 'b_forsta_fyra_x6.png'))
        neutral = [im.crop((0, 0, 48, 48)) for im in strips]
        sheet(neutral, 5, cols=6, bg=('262544', '4b5d67', 'd4c19a')).save(os.path.join(PREV, 'b_alla_neutral.png'))
        for i in range(0, len(strips), 6):
            sheet(strips[i:i + 6], 4, cols=1).save(os.path.join(PREV, 'b_alla_uttryck_%d.png' % (i // 6 + 1)))
    print('ok', want)


if __name__ == '__main__':
    main()
