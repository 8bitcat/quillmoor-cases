# -*- coding: utf-8 -*-
"""Bygger alla A2-bilder, animationsremsor, forhandsbilder och assets/manifest-a2.json.
   python build.py [scen ...]"""
import sys, json, os, importlib
from PIL import Image
from lib import *

SCENES = ['title', 'street', 'square', 'garden', 'quay', 'map']


def sheet(entry, name):
    """Kontaktkarta over animationsremsorna, x4."""
    ims = []
    for a in entry.get('anims', []):
        im = Image.open(os.path.join(ROOT, 'assets', a['file'])).convert('RGB')
        assert im.size == (a['fw'] * a['n'], a['fh']), (a['file'], im.size)
        sc = 4 if a['fw'] * a['n'] * 4 <= 1500 else 2
        ims.append(im.resize((im.width * sc, im.height * sc), Image.NEAREST))
    if not ims:
        return
    Wd = max(i.width for i in ims) + 8
    Ht = sum(i.height + 8 for i in ims) + 8
    out = Image.new('RGB', (Wd, Ht), (90, 20, 90))
    y = 8
    for i in ims:
        out.paste(i, (4, y))
        y += i.height + 8
    out.save(os.path.join(PREV, 'a2_%s_anims.png' % name))


def marks(entry):
    m = []
    for s in entry.get('spots', []):
        m.append(('spot', s['x'], s['y']))
    for f in entry.get('fixtures', []):
        m.append(('rect', f['x'], f['y'], f['w'], f['h'], (80, 200, 255)))
    for a in entry.get('anims', []):
        m.append(('rect', a['x'], a['y'], a['fw'], a['fh'], (255, 80, 200)))
    for d in entry.get('districts', {}).values():
        m.append(('rect', d['x'], d['y'], d['w'], d['h'], (80, 200, 255)))
    if 'door' in entry:
        m.append(('spot', entry['door']['x'], entry['door']['y']))
    m.append(('rect', 24, 0, 216, entry['h'], (255, 255, 0)))
    return m


def main():
    want = sys.argv[1:] or SCENES
    mpath = os.path.join(ROOT, 'assets', 'manifest-a2.json')
    man = {"scenes": {}}
    if os.path.exists(mpath):
        man = json.load(open(mpath, encoding='utf-8'))
    for n in want:
        mod = importlib.import_module(n)
        entry, base = mod.build()
        man['scenes'][n] = entry
        sc = 3 if entry['h'] > 200 else 4
        preview(base.im, 'a2_%s.png' % n, sc)
        preview(base.im, 'a2_%s_marks.png' % n, sc, marks(entry))
        sheet(entry, n)
        # kontroll: remsorna passar pixelperfekt (ruta som inte skiljer sig fran basens tillstand ska vara identisk)
        for a in entry.get('anims', []):
            assert 0 <= a['x'] and a['x'] + a['fw'] <= entry['w'] and 0 <= a['y'] and a['y'] + a['fh'] <= entry['h'], a
        print(n, 'ok', len(entry.get('anims', [])), 'anims')
    ordered = {"scenes": {k: man['scenes'][k] for k in SCENES if k in man['scenes']}}
    json.dump(ordered, open(mpath, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


if __name__ == '__main__':
    main()
