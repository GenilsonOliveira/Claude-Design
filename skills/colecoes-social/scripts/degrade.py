"""Gera um linear-gradient CSS suave (sem a 'marca' da divisão).

Degradê com 2-3 paradas muda de velocidade de repente em cada parada e o olho vê uma linha.
Aqui a opacidade segue uma curva smoothstep com várias paradas.

Uso:
  python degrade.py <direcao> <cor-hex> <inicio%> <fim%> [--inverter] [--paradas 12]

  direcao : to left | to right | to top | to bottom | <ângulo>deg
  inicio  : onde a cor ainda é 0% (transparente)
  fim     : onde a cor já é 100% (sólida)
  --inverter : sólida no início e transparente no fim

Exemplos (canvas 1080x1350):
  # foto à direita, texto à esquerda sobre o papel: sólido a partir de 70% vindo da direita
  python degrade.py "to left" F5F4F0 4 70
  # texto embaixo sobre fundo escuro: sólido até 34% de baixo, some em 64%
  python degrade.py "to top" 0A2540 34 64 --inverter
"""
import argparse


def smooth(t):
    return t * t * (3 - 2 * t)


def degrade(direcao, hexcor, ini, fim, inverter=False, n=12):
    h = hexcor.lstrip('#')
    rgb = ','.join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))
    paradas = []
    for i in range(n + 1):
        t = i / n
        pos = ini + (fim - ini) * t
        a = smooth(t)
        if inverter:
            a = 1 - a
        paradas.append(f'rgba({rgb},{a:.3f}) {pos:.1f}%')
    return f"linear-gradient({direcao},{','.join(paradas)})"


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('direcao')
    p.add_argument('cor')
    p.add_argument('inicio', type=float)
    p.add_argument('fim', type=float)
    p.add_argument('--inverter', action='store_true')
    p.add_argument('--paradas', type=int, default=12)
    o = p.parse_args()
    print(degrade(o.direcao, o.cor, o.inicio, o.fim, o.inverter, o.paradas))
