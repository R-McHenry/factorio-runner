"""A coarse picture of a ground file: python challenge/mapview.py FILE STEP [X0,Y0,X1,Y1]"""
import sys; sys.path.insert(0, '.')
from fk.terrain import load
t = load(sys.argv[1]); st = int(sys.argv[2]); x0, y0, x1, y1 = map(int, sys.argv[3].split(',')) if len(sys.argv) > 3 else t.box
bl = {}
for n, cs in t.blocked.items():
    for c in cs: bl[tuple(c)] = 'L' if 'lava' in n else 'w' if 'water' in n else 'x'
for c in t.cliffs: bl[tuple(c)] = '#'
res = {tuple(c): {'coal': 'c', 'calcite': 'k', 'tungsten-ore': 't', 'sulfuric-acid-geyser': 'G', 'iron-ore': 'i', 'copper-ore': 'u', 'stone': 's', 'scrap': 'S', 'crude-oil': 'O'}.get(n, '?') for n, cs in t.resources.items() for c in cs}
rk = {tuple(c) for v in (t.rocks.values() if isinstance(t.rocks, dict) else []) for c in v}
print('      ' + ''.join(f'{x:<10d}' for x in range(x0, x1, st * 10)))
for y in range(y0, y1, st):
    r = ''
    for x in range(x0, x1, st):
        cs = [(a, b) for a in range(x, x + st) for b in range(y, y + st)]
        g = [res[c] for c in cs if c in res]; b = [bl[c] for c in cs if c in bl]
        r += g[0] if g else (max(set(b), key=b.count) if len(b) * 2 >= len(cs) else b[0].lower() if b else ('o' if any(c in rk for c in cs) else '.'))
    print(f'{y:5d} {r}')
