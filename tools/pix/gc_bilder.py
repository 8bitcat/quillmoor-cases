# Prestationsbilderna till Game Center: app/gc/<id>.png, 512 x 512, spelets egna pixelföremål förstorade utan
# utjämning på en nattblå bricka med mässingsring.   python tools/pix/gc_bilder.py
import os
from PIL import Image, ImageDraw
ROT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
BILD = {  # prestation -> bild i assets/
    'first_case': 'ui/lupp.png', 'lantern_done': 'items/lantern.png', 'harbor_done': 'items/anchor_small.png', 'market_done': 'items/scales.png',
    'market_flawless': 'ui/seal_gold.png', 'flawless5': 'items/monocle.png', 'flawless20': 'items/quill_gold.png', 'streak7': 'ui/flame.png',
    'streak30': 'items/candlestick.png', 'daily10': 'items/tea_cup.png', 'daily50': 'items/newspaper.png', 'curios_all': 'items/curio_marble.png',
    'folk_all': 'items/book.png', 'rank_master': 'ui/rank_4.png',
}
RING = {'market_done': '#3fa796', 'market_flawless': '#3fa796', 'curios_all': '#3fa796', 'streak7': '#e06a4f', 'streak30': '#e06a4f'}
def bricka(ring):
    s = 64  # ritas i 64 x 64 och förstoras x8
    im = Image.new('RGB', (s, s), '#1b1a2e'); d = ImageDraw.Draw(im)
    for y in range(s):
        for x in range(s):
            if (x + y) % 2 == 0 and (x // 8 + y // 8) % 2 == 0: im.putpixel((x, y), (0x26, 0x25, 0x44))
    d.ellipse((5, 5, 58, 58), fill='#12111f'); d.ellipse((6, 6, 57, 57), fill='#8f5a16'); d.ellipse((7, 7, 56, 56), fill=ring)
    d.ellipse((8, 8, 54, 54), fill='#ffd98a'); d.ellipse((9, 9, 56, 56), fill=ring); d.ellipse((10, 10, 53, 53), fill='#12111f')
    d.ellipse((11, 11, 52, 52), fill='#262544'); d.ellipse((13, 13, 52, 52), fill='#343a5e'); d.ellipse((13, 13, 50, 50), fill='#262544')
    for (x, y) in ((31, 2), (32, 2), (31, 60), (32, 60), (2, 31), (2, 32), (60, 31), (60, 32)): im.putpixel((x, y), (0xf2, 0xb1, 0x34))
    return im
os.makedirs(os.path.join(ROT, 'app', 'gc'), exist_ok=True)
for aid, src in BILD.items():
    spr = Image.open(os.path.join(ROT, 'assets', src)).convert('RGBA')
    k = 3 if spr.width <= 16 else 2 if spr.width <= 24 else 1   # 16 -> 48, 24 -> 48, 32 -> 32 (i 64-rutan)
    if spr.width == 32: k = 1
    spr = spr.resize((spr.width * k, spr.height * k), Image.NEAREST)
    im = bricka(RING.get(aid, '#f2b134')).convert('RGBA')
    im.alpha_composite(spr, ((64 - spr.width) // 2, (64 - spr.height) // 2))
    im.convert('RGB').resize((512, 512), Image.NEAREST).save(os.path.join(ROT, 'app', 'gc', aid + '.png'))
print('klart:', len(BILD), 'bilder i app/gc')
