# -*- coding: utf-8 -*-
"""Bygger alla A1-scener, manifestet och forhandsbilderna.
   python build.py            -> alla
   python build.py inn office -> bara de namngivna (manifestet skrivs om helt bara nar alla byggs)"""
import importlib
import json
import os
import sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

ORDER = ['inn', 'clockshop', 'bakery', 'library', 'townhall', 'lighthouse', 'warehouse', 'office']
S = 4


def preview(name, final, entry):
    os.makedirs(lib.PREVIEW, exist_ok=True)
    big = final.im.resize((final.w * S, final.h * S), Image.NEAREST)
    big.save(os.path.join(lib.PREVIEW, 'a1_%s.png' % name))
    ov = big.copy()
    d = ImageDraw.Draw(ov)
    for sp in entry.get('spots', []):
        x, y = sp['x'], sp['y']
        col = {'floor': (0, 255, 255), 'table': (0, 255, 0), 'wall': (255, 0, 255)}[sp['on']]
        d.rectangle([(x - 12) * S, (y - 24) * S, (x + 12) * S - 1, y * S - 1], outline=col, width=2)
        d.text(((x - 11) * S, (y - 23) * S), sp['id'], fill=col)
    for sl in entry.get('slots', []):
        d.rectangle([sl['x'] * S, sl['y'] * S, (sl['x'] + 16) * S - 1, (sl['y'] + 16) * S - 1], outline=(0, 255, 0), width=2)
    for fx in entry.get('fixtures', []):
        d.rectangle([fx['x'] * S, fx['y'] * S, (fx['x'] + fx['w']) * S - 1, (fx['y'] + fx['h']) * S - 1], outline=(255, 255, 0), width=1)
        d.text((fx['x'] * S + 3, fx['y'] * S + 2), fx['id'], fill=(255, 255, 0))
    for a in entry.get('anims', []):
        d.rectangle([a['x'] * S, a['y'] * S, (a['x'] + a['fw']) * S - 1, (a['y'] + a['fh']) * S - 1], outline=(255, 60, 60), width=1)
    for l in entry.get('lights', []):
        d.ellipse([(l['x'] - 2) * S, (l['y'] - 2) * S, (l['x'] + 2) * S, (l['y'] + 2) * S], outline=(255, 255, 255))
    for xx in (24, 240):
        d.line([xx * S, 0, xx * S, final.h * S], fill=(255, 255, 255))
    ov.save(os.path.join(lib.PREVIEW, 'a1_%s_spots.png' % name))
    # animationsremsor x4 under varandra
    strips = []
    for a in entry.get('anims', []):
        im = Image.open(os.path.join(lib.ROOT, 'assets', a['file']))
        strips.append(im.resize((im.width * S, im.height * S), Image.NEAREST))
    if strips:
        W = max(s.width for s in strips); H = sum(s.height + 4 for s in strips)
        sheet = Image.new('RGB', (W, H), (255, 0, 255))
        y = 0
        for s in strips:
            sheet.paste(s, (0, y)); y += s.height + 4
        sheet.save(os.path.join(lib.PREVIEW, 'a1_%s_anims.png' % name))


def check(name, final, entry):
    """Varnar om en plats sticker utanfor x 24-240 eller krockar med en animationsruta eller en annan plats."""
    spots = entry.get('spots', [])
    rects = [(sp['id'], sp['x'] - 12, sp['y'] - 24, 24, 24) for sp in spots]
    rects += [('slot%d' % i, sl['x'], sl['y'], 16, 16) for i, sl in enumerate(entry.get('slots', []))]
    for (sid, x, y, w, h) in rects:
        if x < 24 or x + w > 240 or y < 0 or y + h > final.h:
            print('  VARNING', name, sid, 'utanfor ytan', x, y)
        for a in entry.get('anims', []):
            if x < a['x'] + a['fw'] and a['x'] < x + w and y < a['y'] + a['fh'] and a['y'] < y + h:
                print('  VARNING', name, sid, 'krockar med animation', a['file'])
    for i in range(len(rects)):
        for j in range(i + 1, len(rects)):
            a, b = rects[i], rects[j]
            if a[1] < b[1] + b[3] and b[1] < a[1] + a[3] and a[2] < b[2] + b[4] and b[2] < a[2] + a[4]:
                print('  VARNING', name, a[0], 'och', b[0], 'overlappar')
    on = [sp['on'] for sp in spots]
    if spots and (len(spots) != 7 or on.count('floor') < 4 or on.count('table') < 2 or on.count('wall') < 1):
        print('  VARNING', name, 'fel antal platser', on)
    for a in entry.get('anims', []):
        im = Image.open(os.path.join(lib.ROOT, 'assets', a['file']))
        if im.size != (a['fw'] * a['n'], a['fh']):
            print('  VARNING', name, 'remsans storlek stammer inte', a['file'], im.size)
        # ruta 0 ska vara identisk med bakgrunden pa platsen
        f0 = im.crop((0, 0, a['fw'], a['fh'])).convert('RGB')
        bg = final.im.crop((a['x'], a['y'], a['x'] + a['fw'], a['y'] + a['fh']))
        if f0.tobytes() != bg.convert('RGB').tobytes():
            print('  VARNING', name, 'ruta 0 skiljer sig fran bakgrunden', a['file'])
    ids = [f['id'] for f in entry.get('fixtures', [])]
    if spots and ('window' not in ids or 'door' not in ids or not (3 <= len(ids) <= 5)):
        print('  VARNING', name, 'fixtures', ids)


def main():
    names = [a for a in sys.argv[1:]] or ORDER
    mpath = os.path.join(lib.ROOT, 'assets', 'manifest-a1.json')
    man = {"scenes": {}}
    if os.path.exists(mpath):
        try:
            man = json.load(open(mpath, encoding='utf-8'))
        except Exception:
            pass
    for n in names:
        mod = importlib.import_module(n)
        final, entry = mod.build()
        man['scenes'][n] = entry
        check(n, final, entry)
        preview(n, final, entry)
        print('ok', n, final.w, final.h, [a['file'] for a in entry['anims']])
    ordered = {"scenes": {k: man['scenes'][k] for k in ORDER if k in man['scenes']}}
    with open(mpath, 'w', encoding='utf-8') as f:
        json.dump(ordered, f, indent=1)
    print('manifest', mpath)


if __name__ == '__main__':
    main()
