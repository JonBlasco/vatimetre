# Genera les icones PNG del logo (mateix dibuix que icon.svg). Ús: python genera_icones.py <carpeta>
import sys
from PIL import Image, ImageDraw
def icona(mida, maskable=False):
    S = 8; W = mida * S; k = W / 64
    im = Image.new('RGBA', (W, W), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if maskable: d.rectangle([0, 0, W, W], fill='#1C1F22'); k *= 0.8; o = W * 0.1   # zona segura del 80 %
    else: d.rounded_rectangle([0, 0, W - 1, W - 1], radius=15 * k, fill='#1C1F22'); o = 0
    P = lambda x, y: (o + x * k, o + y * k)
    def cercle(cx, cy, r, **kw): (x, y) = P(cx, cy); d.ellipse([x - r * k, y - r * k, x + r * k, y + r * k], **kw)
    cercle(32, 36, 21.5, outline='#D42A2F', width=round(7 * k))   # PIL dibuixa el traç cap a dins
    cercle(32, 36, 5, fill='#F1F2EF')
    pts = [P((1-t)**2*9 + 2*(1-t)*t*32 + t*t*55, (1-t)**2*52 + 2*(1-t)*t*(-10) + t*t*52) for t in [i / 1200 for i in range(1201)]]
    for x, y in pts: r = 1.6 * k; d.ellipse([x - r, y - r, x + r, y + r], fill='#F1F2EF')   # traç rodó i continu
    cercle(32, 21, 5.6, fill='#1C1F22'); cercle(32, 21, 4.6, fill='#E9AE14')
    return im.resize((mida, mida), Image.LANCZOS)
out = sys.argv[1]
for m in (180, 192, 512): icona(m).save(f'{out}/icon-{m}.png')
icona(512, True).save(f'{out}/icon-maskable-512.png')
print('ok')
