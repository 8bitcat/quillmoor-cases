# -*- coding: utf-8 -*-
"""Bygger A3-scenerna (Marknaden), animationsremsor, forhandsbilder och assets/manifest-a3.json.
   python build.py              -> alla
   python build.py market       -> bara den namngivna
Varje scenmodul har build() -> (entry, PIL-bild av fardig bakgrund)."""
import importlib
import json
import os
import sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common

ORDER = ['market', 'puppet', 'teller']
S = 4
NEED = {
    'market': ['window', 'door', 'counter', 'crate', 'barrel', 'lamp'],
    'puppet': ['window', 'door', 'curtain', 'shelf', 'crate', 'lamp'],
    'teller': ['window', 'door', 'table', 'shelf', 'curtain', 'lamp'],
}


def preview(name, im, entry):
    os.makedirs(common.PREVIEW, exist_ok=True)
    big = im.convert('RGB').resize((im.width * S, im.height * S), Image.NEAREST)
    big.save(os.path.join(common.PREVIEW, 'a3_%s.png' % name))
    ov = big.copy()
    d = ImageDraw.Draw(ov)
    for sp in entry['spots']:
        x, y = sp['x'], sp['y']
        col = {'floor': (0, 255, 255), 'table': (0, 255, 0), 'wall': (255, 0, 255)}[sp['on']]
        d.rectangle([(x - 12) * S, (y - 24) * S, (x + 12) * S - 1, y * S - 1], outline=col, width=2)
        d.text(((x - 11) * S, (y - 23) * S), sp['id'], fill=col)
    for fx in entry['fixtures']:
        d.rectangle([fx['x'] * S, fx['y'] * S, (fx['x'] + fx['w']) * S - 1, (fx['y'] + fx['h']) * S - 1], outline=(255, 255, 0), width=1)
        d.text((fx['x'] * S + 3, fx['y'] * S + 2), fx['id'], fill=(255, 255, 0))
    for a in entry['anims']:
        d.rectangle([a['x'] * S, a['y'] * S, (a['x'] + a['fw']) * S - 1, (a['y'] + a['fh']) * S - 1], outline=(255, 60, 60), width=1)
    for l in entry['lights']:
        d.ellipse([(l['x'] - 2) * S, (l['y'] - 2) * S, (l['x'] + 2) * S, (l['y'] + 2) * S], outline=(255, 255, 255))
    for xx in (24, 240):
        d.line([xx * S, 0, xx * S, im.height * S], fill=(255, 255, 255))
    ov.save(os.path.join(common.PREVIEW, 'a3_%s_spots.png' % name))
    strips = []
    seen = set()
    for a in entry['anims']:
        if a['file'] in seen:
            continue
        seen.add(a['file'])
        s = Image.open(os.path.join(common.ROOT, 'assets', a['file'])).convert('RGB')
        sc = S if s.width * S <= 1600 else 2
        strips.append(s.resize((s.width * sc, s.height * sc), Image.NEAREST))
    if strips:
        Wd = max(s.width for s in strips) + 8
        Ht = sum(s.height + 8 for s in strips) + 8
        sheet = Image.new('RGB', (Wd, Ht), (90, 20, 90))
        y = 8
        for s in strips:
            sheet.paste(s, (4, y))
            y += s.height + 8
        sheet.save(os.path.join(common.PREVIEW, 'a3_%s_anims.png' % name))


def check(name, im, entry):
    """Kontrollerar manifestets regler. Returnerar antal varningar."""
    n = 0

    def warn(*a):
        nonlocal n
        n += 1
        print('  VARNING', name, *a)
    if im.size != (264, 136) or im.mode != 'RGB':
        warn('fel storlek/lage', im.size, im.mode)
    spots = entry['spots']
    on = [sp['on'] for sp in spots]
    if [sp['id'] for sp in spots] != ['s%d' % i for i in range(1, 8)]:
        warn('spots ska vara s1-s7')
    if on.count('floor') < 4 or on.count('table') < 2 or on.count('wall') != 1:
        warn('fel fordelning av platser', on)
    rects = [(sp['id'], sp['x'] - 12, sp['y'] - 24, 24, 24) for sp in spots]
    for sp in spots:
        if not (30 <= sp['x'] <= 234):
            warn(sp['id'], 'x utanfor 30-234')
        if sp['x'] - 12 < 24 or sp['x'] + 12 > 240 or sp['y'] - 24 < 0 or sp['y'] > im.height:
            warn(sp['id'], 'foremalet (24x24) sticker utanfor den synliga ytan')
    for i in range(len(spots)):
        for j in range(i + 1, len(spots)):
            a, b = spots[i], spots[j]
            if abs(a['y'] - b['y']) < 24 and abs(a['x'] - b['x']) < 26:
                warn(a['id'], 'och', b['id'], 'for nara varandra')
    for (sid, x, y, w, h) in rects:
        for a in entry['anims']:
            if x < a['x'] + a['fw'] and a['x'] < x + w and y < a['y'] + a['fh'] and a['y'] < y + h:
                warn(sid, 'krockar med animation', a['file'])
    ids = [f['id'] for f in entry['fixtures']]
    for need in NEED[name]:
        if need not in ids:
            warn('fixture saknas:', need)
    for f in entry['fixtures']:
        if f['x'] < 24 or f['x'] + f['w'] > 240 or f['y'] < 0 or f['y'] + f['h'] > im.height:
            warn('fixture utanfor x 24-240:', f)
    if not entry['anims']:
        warn('ingen animation')
    for a in entry['anims']:
        s = Image.open(os.path.join(common.ROOT, 'assets', a['file']))
        if s.size != (a['fw'] * a['n'], a['fh']):
            warn('remsans storlek stammer inte', a['file'], s.size)
        if a['x'] < 0 or a['y'] < 0 or a['x'] + a['fw'] > im.width or a['y'] + a['fh'] > im.height:
            warn('remsan utanfor bilden', a['file'])
        f0 = s.crop((0, 0, a['fw'], a['fh'])).convert('RGB')
        bg = im.crop((a['x'], a['y'], a['x'] + a['fw'], a['y'] + a['fh'])).convert('RGB')
        if f0.tobytes() != bg.tobytes():
            warn('ruta 0 skiljer sig fran bakgrunden', a['file'])
    for l in entry['lights']:
        if not (0 <= l['x'] < im.width and 0 <= l['y'] < im.height):
            warn('ljus utanfor bilden', l)
    return n


def main():
    names = sys.argv[1:] or ORDER
    mpath = os.path.join(common.ROOT, 'assets', 'manifest-a3.json')
    man = {"scenes": {}}
    if os.path.exists(mpath):
        try:
            man = json.load(open(mpath, encoding='utf-8'))
        except Exception:
            pass
    for n in names:
        mod = importlib.import_module(n)
        entry, im = mod.build()
        man['scenes'][n] = entry
        w = check(n, im, entry)
        preview(n, im, entry)
        print('ok' if not w else 'VARNINGAR', n, im.size, [a['file'] for a in entry['anims']])
    ordered = {"scenes": {k: man['scenes'][k] for k in ORDER if k in man['scenes']}}
    with open(mpath, 'w', encoding='utf-8') as f:
        json.dump(ordered, f, indent=1)
    print('manifest', mpath)


if __name__ == '__main__':
    main()
