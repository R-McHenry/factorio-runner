# ==== p13: two more ports (the circuit lines' asking chests, the east), two more plastic plants
W.flush()
g = 'port8'; W.add(g, 'roboport', 4, -96); W.autopole(g)
g = 'port9'; W.add(g, 'roboport', 64, -44); W.autopole(g)
for c in [c for c, v in W.reserve.items() if v == 'labs']: W.reserve.pop(c)
g = 'plastic2'
for y, d in ((-36, 'S'), (-32, 'N')):
    W.add(g, 'chemical-plant', 57, y, d, recipe='plastic-bar'); hand(g, 55, y, 'W', 'fast-inserter'); hand(g, 59, y, 'W', **limit('plastic-bar', 1000)); W.add(g, 'passive-provider-chest', 60, y)
P(g, (45, -27), 'S', (58, -34), 'W', kind='pipe', avoid=[(46, y) for y in range(-31, -25)]); W.add(g, 'pipe', 57, -34); W.add(g, 'pipe', 56, -34)
W.autopole(g)

# ---- the south-east oil field: eight wells, one trunk of undergrounds with a pump midway, big poles beside it
g2 = __import__('fk.terrain', fromlist=['load']).load(os.path.join(HERE, 'ground2.txt')); W.block |= {tuple(c) for c in g2.blocking()} | {tuple(c) for c in g2.cliffs}
g = 'oil2'
def ugline(g, x0, y0, x1, y1):
    '''a straight run of pipe-to-ground pairs from cell to cell, both ends plain pipe'''
    dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0); d = {(1, 0): 'E', (-1, 0): 'W', (0, 1): 'S', (0, -1): 'N'}[(dx, dy)]
    c = [(x0 + dx * i, y0 + dy * i) for i in range(abs(x1 - x0) + abs(y1 - y0) + 1)]; free = lambda i: c[i] not in W.occ and c[i] not in W.block
    W.add(g, 'pipe', *c[0]); i = 1; n = 0
    while i < len(c) - 1:
        for L in range(min(10, len(c) - 2 - i), 0, -1):
            if free(i) and free(i + L) and (i + L + 1 >= len(c) or free(i + L + 1)): break
        else: W.add(g, 'pipe', *c[i]); i += 1; continue
        if L < 3: W.add(g, 'pipe', *c[i]); i += 1; continue
        W.add(g, 'pipe-to-ground', *c[i], OPP[d]); W.add(g, 'pipe-to-ground', *c[i + L], d); i += L + 1; n += 2
    W.add(g, 'pipe', *c[-1]); return n
for x, y in [(166, 233), (168, 239), (173, 244), (176, 236), (176, 241), (186, 240), (192, 238), (168, 229)]: W.add(g, 'pumpjack', x, y, 'N')
def run(x0, y0, x1, y1):
    for x in range(min(x0, x1), max(x0, x1) + 1):
        for y in range(min(y0, y1), max(y0, y1) + 1): W.add(g, 'pipe', x, y)
run(171, 226, 171, 242); run(167, 231, 170, 231); run(169, 237, 170, 237); run(169, 227, 170, 227); run(172, 242, 174, 242); run(172, 234, 177, 234); run(172, 239, 177, 239)
ugline(g, 193, 236, 188, 236); run(187, 236, 187, 237); ugline(g, 187, 238, 172, 238)
ugline(g, 171, 225, 171, -18); ugline(g, 171, -19, 24, -19); W.add(g, 'pipe', 24, -20)
for x, y in [(64, -21), (94, -21), (124, -21), (154, -21), (174, -17)] + [(174, y) for y in range(13, 200, 30)] + [(174, 221)]: W.add(g, 'big-electric-pole', x, y)
W.autopole(g); W.connect(g)
print('oil2', __import__('collections').Counter(W.ents[k]['name'] for k in W.groups[g]))
job('job_ptgb', R4, 'S', 'pipe-to-ground', 90); job('job_jackb', R4, 'E', 'pumpjack', 8, mach=A2); job('job_bigpoleb', R4, 'W', 'big-electric-pole', 16)
