"""Folha de contato numerada de uma pasta de imagens (só PIL).

Uso:
  python folha_contato.py <pasta> <saida.jpg> [--colunas 8] [--largura 2400] [--fundo EFEFEF]

- Ordena por nome; numera cada miniatura com o índice e o nome do arquivo.
- PNG com transparência é composto sobre o --fundo (evita o falso "preto" do alfa descartado).
- Imprime duplicatas exatas (mesmo conteúdo) para você descontar do total.
"""
import argparse
import hashlib
import os
from PIL import Image, ImageDraw

EXT = ('.png', '.jpg', '.jpeg', '.webp', '.gif')


def hex2rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def main():
    a = argparse.ArgumentParser()
    a.add_argument('pasta')
    a.add_argument('saida')
    a.add_argument('--colunas', type=int, default=8)
    a.add_argument('--largura', type=int, default=2400)
    a.add_argument('--fundo', default='EFEFEF')
    o = a.parse_args()

    arquivos = sorted(f for f in os.listdir(o.pasta) if f.lower().endswith(EXT))
    if not arquivos:
        raise SystemExit('nenhuma imagem')
    fundo = hex2rgb(o.fundo)
    cel = o.largura // o.colunas
    th = int(cel * 1.25)  # 4:5 + faixa do rótulo
    linhas = -(-len(arquivos) // o.colunas)
    folha = Image.new('RGB', (cel * o.colunas, th * linhas), (255, 255, 255))
    d = ImageDraw.Draw(folha)
    hashes = {}
    for i, f in enumerate(arquivos):
        p = os.path.join(o.pasta, f)
        with open(p, 'rb') as fh:
            hv = hashlib.md5(fh.read()).hexdigest()
        hashes.setdefault(hv, []).append(f)
        im = Image.open(p)
        im.seek(0)
        im = im.convert('RGBA')
        base = Image.new('RGBA', im.size, fundo + (255,))
        im = Image.alpha_composite(base, im).convert('RGB')
        im.thumbnail((cel - 8, th - 30))
        x, y = (i % o.colunas) * cel, (i // o.colunas) * th
        folha.paste(im, (x + (cel - im.width) // 2, y + 4))
        d.text((x + 6, y + th - 22), f'{i + 1:02d} {f[:28]}', fill=(0, 0, 0))
    folha.save(o.saida, quality=88)
    print(o.saida, folha.size, len(arquivos), 'imagens')
    for v in hashes.values():
        if len(v) > 1:
            print('duplicata:', ', '.join(v))


if __name__ == '__main__':
    main()
