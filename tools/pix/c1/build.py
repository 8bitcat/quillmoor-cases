# -*- coding: utf-8 -*-
"""Bygger alla foremal (assets/items/<id>.png), manifest-c1.json och forhandsbilder.
   python build.py            -> allt
   python build.py batch1     -> bara forhandsbild for en omgang (allt byggs anda)
"""
import importlib, json, os, sys
from PIL import Image, ImageDraw
from pal import render

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
OUT = os.path.join(ROOT, 'assets', 'items')
PREV = os.path.join(ROOT, 'assets', '_preview')
BATCHES = ['batch1', 'batch2', 'batch3', 'batch4', 'batch5', 'batch6']

SPEC = ("pocketwatch pumpkin mayorhat pie key lantern book accordion medal weathervane bell "
        "letter map teapot cup figurehead violin telescope_small painting ring spyglass cheese compass fishing_rod "
        "music_box candlestick umbrella birdcage quill_gold anchor_small bottle_ship parrot_statue stamp_album "
        "prints_big prints_small prints_paw glove feather button thread hair_grey hair_red hair_black hair_blonde "
        "hair_white hair_brown hair_auburn flour fish_scales oil_stain soot soil ink_blot wax_drip tar_smear juice_stain "
        "rosin_dust pomade_tin perfume_bottle lampoil_can pipe_ash peppermint tea_cup ticket torn_note handkerchief "
        "broken_glass candle_stub rope_knot cane_marks petal crumbs monocle coin ribbon scissors bottle ladder_marks "
        "glasses_case scarf_thread match crowbar wet_footprints "
        "stool broom bucket sack newspaper crate_small barrel_small basket mop boots_pair coat_hook "
        "flowerpot fish_crate bread_basket book_stack").split()


def sheet(ids, imgs, bg, scale=8, cols=5):
    cell = 24 * scale + 16
    rows = (len(ids) + cols - 1) // cols
    im = Image.new('RGB', (cols * cell, rows * (cell + 12)), bg)
    d = ImageDraw.Draw(im)
    for i, k in enumerate(ids):
        x = (i % cols) * cell + 8; y = (i // cols) * (cell + 12) + 8
        big = imgs[k].resize((24 * scale, 24 * scale), Image.NEAREST)
        im.paste(big, (x, y), big)
        # akta storlek x1 och x3 i hornet, for att doma lasbarhet
        im.paste(imgs[k], (x, y + 24 * scale - 24), imgs[k])
        d.text((x + 2, y + 24 * scale + 2), k, fill=(255, 255, 255) if sum(bg) < 300 else (0, 0, 0))
    return im


def main():
    os.makedirs(OUT, exist_ok=True); os.makedirs(PREV, exist_ok=True)
    imgs = {}; per = {}
    for b in BATCHES:
        try:
            m = importlib.import_module(b)
        except ImportError:
            continue
        per[b] = list(m.ITEMS.keys())
        opts = getattr(m, 'OPTS', {})
        for k, src in m.ITEMS.items():
            if k in imgs:
                raise SystemExit('dubblett: ' + k)
            imgs[k] = render(src, k, **opts.get(k, {}))
            imgs[k].save(os.path.join(OUT, k + '.png'))
    unknown = [k for k in imgs if k not in SPEC]
    missing = [k for k in SPEC if k not in imgs]
    manifest = {'items': {k: 'items/%s.png' % k for k in SPEC if k in imgs}}
    with open(os.path.join(ROOT, 'assets', 'manifest-c1.json'), 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=1)
    want = sys.argv[1:] or list(per.keys())
    for b in want:
        ids = per[b]
        sheet(ids, imgs, (0x26, 0x25, 0x44)).save(os.path.join(PREV, 'c1_%s_dark.png' % b))
        sheet(ids, imgs, (0xb5, 0x9f, 0x78)).save(os.path.join(PREV, 'c1_%s_light.png' % b))
    if not sys.argv[1:]:
        allids = [k for k in SPEC if k in imgs]
        for nm, bg in (('dark', (0x26, 0x25, 0x44)), ('light', (0xb5, 0x9f, 0x78)), ('stone', (0x64, 0x79, 0x8a))):
            sheet(allids, imgs, bg, scale=3, cols=12).save(os.path.join(PREV, 'c1_all_%s.png' % nm))
    print('klara: %d/%d  saknas: %s  okanda: %s' % (len(imgs) - len(unknown), len(SPEC), missing, unknown))


if __name__ == '__main__':
    sys.path.insert(0, HERE)
    main()
