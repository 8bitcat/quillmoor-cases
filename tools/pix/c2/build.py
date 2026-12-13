# -*- coding: utf-8 -*-
"""Bygger allt i C2 och skriver assets/manifest-c2.json. Kör: python build.py"""
import json, os, subprocess, sys
from PIL import Image
import px, icons, trophies, ranks, fx, logo, appicon

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    # varje modul bygger sina filer och sina förhandsbilder
    for mod in ('icons', 'trophies', 'ranks', 'fx', 'logo', 'appicon'):
        subprocess.check_call([sys.executable, os.path.join(HERE, mod + '.py')])
    manifest = {
        'trophies': {'trophy_%d' % n: {'file': 'items/trophy_%d.png' % n, 'desc': desc}
                     for n, (_, desc) in enumerate(trophies.T, 1)},
        'icons': {n: 'ui/%s.png' % n for n in icons.ORDER},
        'ranks': ['ui/rank_%d.png' % n for n in range(1, 5)],
        'fx': {'glint': {'file': 'ui/glint.png', 'fw': 9, 'fh': 9, 'n': 4}},
        'ui': {k: 'ui/%s.png' % k for k in ('seal', 'seal_gold', 'logo', 'cork', 'parchment', 'wood', 'night')},
        'appicon': 'icon/appicon-1024.png',
    }
    with open(os.path.join(px.ASSETS, 'manifest-c2.json'), 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    check(manifest)


def check(m):
    """Kontroll: filerna finns, har rätt storlek, och alfa är 0 eller 255."""
    want = {}
    for k, v in m['trophies'].items():
        want[v['file']] = (16, 16)
    for k, v in m['icons'].items():
        want[v] = (16, 16)
    for v in m['ranks']:
        want[v] = (32, 32)
    want['ui/glint.png'] = (36, 9)
    for k in ('seal', 'seal_gold', 'cork', 'parchment', 'wood', 'night'):
        want['ui/%s.png' % k] = (32, 32)
    want['ui/logo.png'] = (200, 56)
    want['icon/appicon-1024.png'] = (1024, 1024)
    want['icon/appicon-64.png'] = (64, 64)
    bad = 0
    for rel, size in sorted(want.items()):
        path = os.path.join(px.ASSETS, rel)
        if not os.path.exists(path):
            print('SAKNAS', rel); bad += 1; continue
        im = Image.open(path)
        if im.size != size:
            print('FEL STORLEK', rel, im.size, size); bad += 1
        if rel.startswith('icon/'):
            if im.mode != 'RGB':
                print('IKONEN HAR ALFA', rel, im.mode); bad += 1
            continue
        a = im.convert('RGBA').getchannel('A')
        vals = set(a.getdata())
        if vals - {0, 255}:
            print('HALVGENOMSKINLIGT', rel, sorted(vals)[:5]); bad += 1
        if rel.split('/')[-1][:-4] in ('cork', 'parchment', 'wood', 'night') and vals != {255}:
            print('TEXTUR MED HÅL', rel); bad += 1
        # inget rent svart
        if (0, 0, 0, 255) in set(im.convert('RGBA').getdata()):
            print('RENT SVART', rel); bad += 1
    print('kontroll: %d filer, %d fel' % (len(want), bad))


if __name__ == '__main__':
    main()
