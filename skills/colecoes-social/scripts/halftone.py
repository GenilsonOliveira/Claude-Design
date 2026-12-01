"""Foto -> retícula (halftone) em duas cores.

Uso:
  python halftone.py entrada.jpg saida.jpg --cor-tinta <hex da marca> --cor-papel <hex do fundo>
                     [--trama 7] [--angulo 45] [--gama 0.7] [--largura 1400]

Padrão testado em produção: trama de 7px a 45°, gama 0.7 (clareia os médios para a
retícula não ficar escura demais) e raio máximo 0.66 da célula. Só PIL.
Não use em rosto/pele em close.
"""
import argparse
from PIL import Image, ImageOps, ImageEnhance, ImageDraw, ImageStat


def hex2rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def halftone(im, trama=7, tinta=(20, 20, 20), papel=(245, 244, 240), angulo=45, gama=0.7, raio=0.66):
    g = ImageOps.grayscale(im)
    g = ImageEnhance.Contrast(g).enhance(1.05)
    g = g.point(lambda p: int(255 * ((p / 255) ** gama)))
    W, H = g.size
    S = 2  # supersampling
    big = g.resize((W * S, H * S))
    r = big.rotate(angulo, expand=True, fillcolor=255)
    tela = Image.new('L', r.size, 255)
    d = ImageDraw.Draw(tela)
    c = trama * S
    for y in range(0, r.size[1], c):
        for x in range(0, r.size[0], c):
            box = r.crop((x, y, x + c, y + c))
            v = ImageStat.Stat(box).mean[0]
            rad = (1 - v / 255) ** 0.9 * c * raio
            if rad > 0.6:
                d.ellipse((x + c / 2 - rad, y + c / 2 - rad, x + c / 2 + rad, y + c / 2 + rad), fill=0)
    volta = tela.rotate(-angulo, expand=True, fillcolor=255)
    bw, bh = volta.size
    volta = volta.crop(((bw - W * S) // 2, (bh - H * S) // 2,
                        (bw - W * S) // 2 + W * S, (bh - H * S) // 2 + H * S)).resize((W, H), Image.LANCZOS)
    return ImageOps.colorize(volta, tinta, papel)


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('entrada')
    a.add_argument('saida')
    a.add_argument('--cor-tinta', default='141414', help='cor escura da marca (hex)')
    a.add_argument('--cor-papel', default='F5F4F0', help='cor do fundo (hex)')
    a.add_argument('--trama', type=int, default=7)
    a.add_argument('--angulo', type=float, default=45)
    a.add_argument('--gama', type=float, default=0.7)
    a.add_argument('--largura', type=int, default=1400, help='redimensiona antes (0 = original)')
    o = a.parse_args()
    im = Image.open(o.entrada).convert('RGB')
    if o.largura and im.width > o.largura:
        im = im.resize((o.largura, round(im.height * o.largura / im.width)), Image.LANCZOS)
    out = halftone(im, o.trama, hex2rgb(o.cor_tinta), hex2rgb(o.cor_papel), o.angulo, o.gama)
    out.save(o.saida, quality=90)
    print(o.saida, out.size)
