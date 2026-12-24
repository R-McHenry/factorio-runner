"""A stage as text: python draw.py STAGE"""
import sys
st = sys.argv[1]; g = {}
for l in open(f'out/{st}_floor.txt').read().split():
    y, a, b = map(int, l.split(','))
    for x in range(a, b + 1): g[x, y] = '.'
from make_ship import SIZE
s = Ship = None
for l in open(f'out/{st}.fkp'):
    p = l.split()
    if p[0] == 'e':
        x, y = map(int, p[3].split(',')); w, h = SIZE.get(p[2], (1, 1)); c = {'transport-belt': '^>v<'['NESW'.index(p[4])] if len(p) > 4 and p[4] in 'NESW' else '^', 'medium-electric-pole': '+', 'fast-inserter': 'i', 'bulk-inserter': 'i', 'long-handed-inserter': 'l', 'pipe-to-ground': 'P'}.get(p[2], p[2][0])
        for i in range(x - w // 2, x - w // 2 + w):
            for j in range(y - h // 2, y - h // 2 + h): g[i, j] = c
for y in range(min(b for a, b in g), max(b for a, b in g) + 1): print("%4d " % y + ''.join(g.get((x, y), ' ') for x in range(-25, 21)))
