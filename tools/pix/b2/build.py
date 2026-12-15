# -*- coding: utf-8 -*-
"""Bygger del B2 (1.1): fyra nya stadsbor, portierns atta rockar, manifest och forhandsbilder.
   python build.py            allt
   python build.py work       bara arbetsbilder (inga filer i assets/), i mappen B2_WORK"""
import os, sys, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'b'))
sys.path.insert(0, HERE)
from PIL import Image
from eng import hx
from face import EXPR
import chars5

ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
OUT = os.path.join(ROOT, 'assets', 'chars')
PREV = os.path.join(ROOT, 'assets', '_preview')
NEW = ['tilda', 'oskar', 'mirabel', 'bram']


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


def old(name):
    return Image.open(os.path.join(OUT, name + '.png')).convert('RGBA')


def check(im, name):
    assert set(im.getchannel('A').tobytes()) <= {0, 255}, name
    return im


def main():
    work = sys.argv[1:] == ['work']
    wdir = os.environ.get('B2_WORK', PREV)
    strips = {k: check(strip(chars5.CHARS[k]), k) for k in NEW}
    neutral = [strips[k].crop((0, 0, 48, 48)) for k in NEW]
    # jamforelse: de nya bland nagra av de gamla
    mixn = []
    for a, b in zip(NEW, ('ada', 'hattie', 'nell', 'percy')):
        mixn += [old(b).crop((0, 0, 48, 48)), strips[a].crop((0, 0, 48, 48))]
    import minis2, coats
    ms = {k: check(minis2.mini(k), 'mini_' + k) for k in NEW}
    mixm = [old('mini_ada'), ms['oskar'], ms['bram'], old('mini_juno'), old('mini_you'), old('mini_nell'), ms['tilda'],
            ms['mirabel'], old('mini_edmund'), old('mini_gus')]
    cs, cm = coats.build(OUT)
    if work:
        sheet(neutral, 8, cols=4, bg=('262544', '4b5d67', 'd4c19a')).save(os.path.join(wdir, 'w_neutral.png'))
        sheet([strips[k] for k in NEW], 5, cols=1).save(os.path.join(wdir, 'w_uttryck.png'))
        sheet(mixn, 4, cols=4, bg=('262544', '4b5d67', 'd4c19a')).save(os.path.join(wdir, 'w_jamfor.png'))
        sheet(mixm, 8, cols=5, bg=('4b5d67', 'd4c19a', '262544')).save(os.path.join(wdir, 'w_minis.png'))
        sheet([old('you').crop((0, 0, 48, 48))] + [cs[k].crop((0, 0, 48, 48)) for k in coats.ORDER], 5, cols=3,
              bg=('262544', '4b5d67', 'd4c19a')).save(os.path.join(wdir, 'w_rockar.png'))
        sheet([old('mini_you')] + [cm[k] for k in coats.ORDER], 8, cols=3, bg=('4b5d67', 'd4c19a', '262544')).save(os.path.join(wdir, 'w_rockar_mini.png'))
        print('work ok')
        return
    ids = NEW + ['you_' + n for n in coats.ORDER]
    man = {'portraits': {}, 'minis': {}}
    for k in NEW:
        strips[k].save(os.path.join(OUT, k + '.png'))
        ms[k].save(os.path.join(OUT, 'mini_%s.png' % k))
    for n in coats.ORDER:
        check(cs[n], n).save(os.path.join(OUT, 'you_%s.png' % n))
        check(cm[n], n).save(os.path.join(OUT, 'mini_you_%s.png' % n))
    for k in ids:
        man['portraits'][k] = {'file': 'chars/%s.png' % k, 'fw': 48, 'fh': 48, 'frames': list(EXPR)}
    for k in ids:
        man['minis'][k] = {'file': 'chars/mini_%s.png' % k, 'fw': 20, 'fh': 28, 'n': 2}
    with open(os.path.join(ROOT, 'assets', 'manifest-b2.json'), 'w', encoding='utf-8') as fh:
        json.dump(man, fh, indent=1)
    # forhandsbilder x4
    sheet(neutral + mixn, 4, cols=4, bg=('262544', '4b5d67', 'd4c19a')).save(os.path.join(PREV, 'b2_nya_neutral.png'))
    sheet([strips[k] for k in NEW], 4, cols=1).save(os.path.join(PREV, 'b2_nya_uttryck.png'))
    sheet([ms[k] for k in NEW] + mixm, 4, cols=7, bg=('4b5d67', 'd4c19a', '262544')).save(os.path.join(PREV, 'b2_minis.png'))
    a = sheet([old('you').crop((0, 0, 48, 48))] + [cs[k].crop((0, 0, 48, 48)) for k in coats.ORDER], 4, cols=9,
              bg=('262544', '4b5d67', 'd4c19a'))
    b = sheet([old('mini_you')] + [cm[k] for k in coats.ORDER], 4, cols=9, bg=('4b5d67', 'd4c19a', '262544'), pad=6)
    both = Image.new('RGBA', (max(a.width, b.width), a.height + b.height), hx('262544') + (255,))
    both.paste(a, (0, 0))
    both.paste(b, (0, a.height))
    both.save(os.path.join(PREV, 'b2_rockar.png'))
    print('ok', ids)


if __name__ == '__main__':
    main()
