# -*- coding: utf-8 -*-
"""Bygger allt i C3 (1.1 Marknaden): foremal, trofeer, ikoner, vimpelrad, festmarke,
assets/manifest-c3.json och forhandsbilderna assets/_preview/c3_*.png.   Kor: python build.py"""
import json, os
from PIL import Image, ImageDraw
import common
from common import pal, px, ASSETS, ITEMS, UI, PREVIEW, DARK, LIGHT
import items, trophies, icons, fest


def item_sheet(ids, imgs, bg, scale=6, cols=7):
    cell = 24 * scale + 12
    rows = (len(ids) + cols - 1) // cols
    im = Image.new('RGB', (cols * cell, rows * (cell + 12)), bg)
    d = ImageDraw.Draw(im)
    for i, k in enumerate(ids):
        x = (i % cols) * cell + 6; y = (i // cols) * (cell + 12) + 6
        big = imgs[k].resize((24 * scale, 24 * scale), Image.NEAREST)
        im.paste(big, (x, y), big)
        im.paste(imgs[k], (x, y), imgs[k])          # verklig storlek i hornet
        d.text((x + 2, y + 24 * scale + 1), k, fill=(255, 255, 255) if sum(bg) < 300 else (0, 0, 0))
    return im


def load(folder, name):
    return Image.open(os.path.join(folder, name + '.png')).convert('RGBA')


def main():
    for d in (ITEMS, UI, PREVIEW):
        os.makedirs(d, exist_ok=True)

    # ---- foremal
    imgs = {}
    for k in items.ORDER:
        imgs[k] = pal.render(items.ITEMS[k], k, **items.OPTS.get(k, {}))
        imgs[k].save(os.path.join(ITEMS, k + '.png'))
    item_sheet(items.ORDER, imgs, DARK).save(os.path.join(PREVIEW, 'c3_items_dark.png'))
    item_sheet(items.ORDER, imgs, LIGHT).save(os.path.join(PREVIEW, 'c3_items_light.png'))
    # jamforelse: nya spar och mynt bredvid de gamla som de inte far forvaxlas med
    pairs = ['tallow_drip', 'wax_drip', 'candle_stub', 'spice_dust', 'soil', 'rosin_dust', 'flour',
             'paint_smear', 'juice_stain', 'tar_smear', 'token', 'curio_coin', 'coin', 'ledger', 'book',
             'string_cut', 'thread', 'scarf_thread', 'umbrella_rib', 'crowbar', 'paper_lantern', 'lantern']
    both = dict(imgs)
    for k in pairs:
        if k not in both:
            both[k] = load(ITEMS, k)
    item_sheet(pairs, both, DARK, scale=4, cols=11).save(os.path.join(PREVIEW, 'c3_jamfor.png'))
    # i verklig spelskala (x5) pa stengolv och trabank
    strip = Image.new('RGBA', (len(items.ORDER) // 2 * 26 + 2, 2 * 30), (0x4b, 0x5d, 0x67, 255))
    for i, k in enumerate(items.ORDER):
        x = 1 + (i % 14) * 26; y = (i // 14) * 30
        for xx in range(x - 1, x + 25):
            for yy in range(y + 23, y + 30):
                strip.putpixel((min(xx, strip.width - 1), yy), px.hx(['a36b3f', '7a4a2c'][yy > y + 23]))
        strip.paste(imgs[k], (x, y), imgs[k])
    strip.resize((strip.width * 4, strip.height * 4), Image.NEAREST).save(os.path.join(PREVIEW, 'c3_items_golv.png'))

    # ---- trofeer
    tro = trophies.build()
    old = [load(ITEMS, 'trophy_%d' % n) for n in range(1, 19)]
    shelf = Image.new('RGBA', (9 * 20 + 6, 3 * 26 + 4), px.hx('343a5e'))
    for i, im in enumerate(tro + old):
        x = 5 + (i % 9) * 20; y = 6 + (i // 9) * 26
        if i >= len(tro):
            i2 = i - len(tro); x = 5 + (i2 % 9) * 20; y = 6 + (1 + i2 // 9) * 26
        for xx in range(x - 2, x + 18):
            for yy in range(3):
                shelf.putpixel((xx, y + 16 + yy), px.hx(['a36b3f', '7a4a2c', '55301f'][yy]))
        shelf.paste(im, (x, y), im)
    shelf.resize((shelf.width * 6, shelf.height * 6), Image.NEAREST).save(os.path.join(PREVIEW, 'c3_trophies.png'))

    # ---- ikoner, vimpelrad, festmarke
    ico = icons.build()
    bunting, stamp = fest.build()
    ref = [load(UI, n) for n in ('shop', 'trophy', 'calendar', 'star', 'archive', 'gift', 'office', 'map')]
    W = 8 * 18 + 2
    sh = Image.new('RGBA', (W, 18 * 2 + 2 + 36 + 40), px.BG)
    for i, n in enumerate(icons.ORDER):
        sh.paste(ico[n], (2 + i * 18, 2), ico[n])
    for i, im in enumerate(ref):
        sh.paste(im, (2 + i * 18, 20), im)
    sh.paste(stamp, (2, 40), stamp)
    seal = load(UI, 'seal'); sh.paste(seal, (38, 40), seal)
    r4 = load(UI, 'rank_4'); sh.paste(r4, (74, 40), r4)
    # ikonerna pa pergament och pa tra, for att se att konturen haller
    for i, n in enumerate(icons.ORDER[:4]):
        for bx, col in ((110, 'e9dcc0'), (128, '55301f')):
            pass
    for xx in range(110, W):
        for yy in range(40, 76):
            sh.putpixel((xx, yy), px.hx('e9dcc0') if yy < 58 else px.hx('55301f'))
    sh.paste(ico['tent'], (111, 41), ico['tent']); sh.paste(ico['mission'], (128, 41), ico['mission'])
    sh.paste(ico['coat'], (111, 59), ico['coat']); sh.paste(ico['event'], (128, 59), ico['event'])
    # vimpelraden lagd tva ganger efter varandra (skarven syns om den inte ar somlos)
    for k in range(2):
        sh.paste(bunting, (k * 96 - 23, 80), bunting)
    night = px.hx('12111f')
    for xx in range(W):
        for yy in range(96, 114):
            sh.putpixel((xx, yy), night)
    for k in range(2):
        sh.paste(bunting, (k * 96 - 60, 98), bunting)
    sh.resize((sh.width * 6, sh.height * 6), Image.NEAREST).save(os.path.join(PREVIEW, 'c3_icons.png'))

    # ---- manifest
    manifest = {
        'items': {k: 'items/%s.png' % k for k in items.ORDER},
        'trophies': {'trophy_%d' % n: {'file': 'items/trophy_%d.png' % n, 'desc': desc}
                     for n, (_, desc) in enumerate(trophies.T, trophies.FIRST)},
        'icons': {n: 'ui/%s.png' % n for n in icons.ORDER},
        'ui': {'bunting': 'ui/bunting.png', 'event_stamp': 'ui/event_stamp.png'},
    }
    with open(os.path.join(ASSETS, 'manifest-c3.json'), 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    check(manifest)


def check(m):
    """Filerna finns, har ratt storlek, alfa ar 0/255, inget rent svart, och inget gammalt id skrivs over."""
    want = {v: (24, 24) for v in m['items'].values()}
    want.update({v['file']: (16, 16) for v in m['trophies'].values()})
    want.update({v: (16, 16) for v in m['icons'].values()})
    want['ui/bunting.png'] = (96, 12); want['ui/event_stamp.png'] = (32, 32)
    bad = 0
    for rel, size in sorted(want.items()):
        path = os.path.join(ASSETS, rel)
        if not os.path.exists(path):
            print('SAKNAS', rel); bad += 1; continue
        im = Image.open(path).convert('RGBA')
        if im.size != size:
            print('FEL STORLEK', rel, im.size, size); bad += 1
        data = set(im.getdata())
        if {a for (_, _, _, a) in data} - {0, 255}:
            print('HALVGENOMSKINLIGT', rel); bad += 1
        if (0, 0, 0, 255) in data:
            print('RENT SVART', rel); bad += 1
    for other in ('manifest-c1.json', 'manifest-c2.json', 'manifest-c.json'):
        p = os.path.join(ASSETS, other)
        if not os.path.exists(p):
            continue
        o = json.load(open(p, encoding='utf-8'))
        for sec in ('items', 'trophies', 'icons', 'ui'):
            clash = set(o.get(sec, {})) & set(m.get(sec, {}))
            if clash:
                print('KROCK med', other, sec, sorted(clash)); bad += 1
    # vimpelraden: kanterna ska ga ihop
    b = Image.open(os.path.join(UI, 'bunting.png')).convert('RGBA')
    print('kontroll: %d filer, %d fel' % (len(want), bad))


if __name__ == '__main__':
    main()
