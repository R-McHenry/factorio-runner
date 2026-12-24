"""City building steps in the real game.  python challenge/step.py yard | ports | block i j | trains | check"""
from city import *; from g import *
PHASE = [(i, j) for i in range(3) for j in range(3)]
def yard(g, cells=PHASE, segs=None):
    Y, B = make(cells, segs or box_segs(0, 0, 2, 2)); L = Y.out(); print('yard', L.clash[:4], L.bill()); print(L.paste(g)); return L
def ports(g, cells=PHASE):
    L = Layout()
    for c in cells:
        if c not in PLAN: b = Block(*c); [b.at("roboport", px, py, 4, 4) for px, py in PADS]
        else: b = PLAN[c][1](*c)
        for e in b.L.ents:
            if e['name'] == 'roboport': L.add('roboport', e['position']['x'], e['position']['y'], 0, 4, 4)
    lay(g, L)
def blocks(g, *cells):
    for c in cells:
        if c not in PLAN: b = Block(*c); [b.at("roboport", px, py, 4, 4) for px, py in PADS]
        b = PLAN[c][1](*c); M = Layout()
        for e in b.L.ents:
            if e['name'] != 'roboport': M.ents.append(e); e['entity_number'] = len(M.ents)
        P, C = stands(g); M.occ = {k: v for k, v in b.L.occ.items() if v != 'roboport'}
        M.wires = []; print(c, PLAN[c][0]); evict(g, M); lay(g, M)
def settle(g, rounds=3, m=3):
    for i in range(rounds): run(g, m); print(bridge(g), '|', light(g), '|', ghosts(g))
if __name__ == '__main__':
    g = main(); c, a = sys.argv[1], sys.argv[2:]
    if c == 'yard': yard(g)
    elif c == 'ports': ports(g)
    elif c == 'block': n = list(map(int, a)); blocks(g, *zip(n[::2], n[1::2])); settle(g, 2)
    elif c == 'settle': settle(g, int(a[0]), float(a[1]))
