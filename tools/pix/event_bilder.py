# Bilderna till händelsen «Marknadsfesten» i App Store (ingen text i bilden, samma på alla språk):
#   app/store/event/marknaden/kort.jpg 1920 x 1080 och sida.jpg 1080 x 1920.   python tools/pix/event_bilder.py
import os
from PIL import Image
ROT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
UT = os.path.join(ROT, 'app', 'store', 'event', 'marknaden')
def scen(n): return Image.open(os.path.join(ROT, 'assets', 'scenes', n + '.png')).convert('RGB')
def fig(n):
    f = Image.open(os.path.join(ROT, 'assets', 'chars', 'mini_' + n + '.png')).convert('RGBA')
    return f.crop((0, 0, f.width // 2, f.height))   # första rutan av två
def med_folk(im, golv_y, xs):
    im = im.convert('RGBA')
    for n, x in zip(('tilda', 'oskar', 'mirabel', 'bram'), xs):
        f = fig(n); im.alpha_composite(f, (x - f.width // 2, golv_y - f.height))
    return im.convert('RGB')
os.makedirs(UT, exist_ok=True)
m = med_folk(scen('market'), 128, (92, 120, 150, 178))
k = m.resize((m.width * 8, m.height * 8), Image.NEAREST)          # 2112 x 1088
k.crop((96, 4, 96 + 1920, 4 + 1080)).save(os.path.join(UT, 'kort.jpg'), quality=93)
# sidan: marknaden överst (mitten av scenen), spåkvinnans tält under, en mässingslist emellan
s = Image.new('RGB', (1080, 1920), '#1b1a2e')
s.paste(k.crop((516, 0, 516 + 1080, 1088)), (0, 0))
t = scen('teller'); t = t.resize((t.width * 8, t.height * 8), Image.NEAREST)
s.paste(t.crop((700, 264, 700 + 1080, 1088)), (0, 1096))
for y, c in ((1088, '#8f5a16'), (1090, '#f2b134'), (1094, '#8f5a16')): s.paste(c, (0, y, 1080, y + (4 if c == '#f2b134' else 2)))
s.save(os.path.join(UT, 'sida.jpg'), quality=93)
print('klart', k.size)
