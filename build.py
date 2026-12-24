"""Draws every layout of the run, in the order things are built. `python challenge/build.py` rewrites challenge/out/*.fkp."""
from lib import *
W = World()
P = W.path
# ---- the kit that stands
W.add('kit', 'roboport', 8, 8)
for x, y in [(8, 15), (12, 15), (16, 15), (8, 19), (12, 19), (16, 19)]: W.add('kit', 'solar-panel', x, y)
for x, y in [(21, 15), (21, 19)]: W.add('kit', 'accumulator', x, y)
for x, y in [(8, 11), (10, 14), (14, 14), (10, 18), (14, 18), (21, 13), (21, 17)]: W.add('kit', 'medium-electric-pole', x, y)
for x, y in [(2, 8), (3, 8), (4, 8), (2, 9), (3, 9), (4, 9)]: W.add('kit', 'storage-chest', x, y)
for x in (6, 11, 16):
    for a in range(-1, 2):
        for b in range(-1, 2): W.reserve[(x + a, -10 + b)] = 'well'

# ---- S1 the kit's reactor: 2 of its exchangers, 4 of its turbines
def plant(g='plant', X=-12, Y=-14):
    a = W.add(g, 'nuclear-reactor', X, Y, read_temperature=True, temperature_signal={"name": "signal-T", "type": "virtual"})
    b = W.add(g, 'inserter', X - 3, Y, 'W', circuit_enabled=True, circuit_condition={"comparator": "<", "constant": 650, "first_signal": {"name": "signal-T", "type": "virtual"}})
    W.wire(a, b, 'red')
    W.add(g, 'requester-chest', X - 4, Y, **reqs(uranium_fuel_cell=1))
    W.add(g, 'inserter', X + 3, Y, 'W'); W.add(g, 'iron-chest', X + 4, Y)
    for x, y in [(-2, 3), (-2, 4), (-2, 5), (-1, 5), (0, 5), (1, 5), (2, 3), (2, 4), (2, 5)]: W.add(g, 'heat-pipe', X + x, Y + y)
    for x in (-2, 2):
        W.add(g, 'heat-exchanger', X + x, Y + 6, 'S')
        W.add(g, 'steam-turbine', X + x, Y + 10, 'S'); W.add(g, 'steam-turbine', X + x, Y + 15, 'S')
    W.add(g, 'pipe', X, Y + 6)
    W.add(g, 'offshore-pump', -33, -33)
    P(g, (-33, -32), 'S', (X - 4, Y + 6), 'E', kind='pipe', maxug=1)
    W.autopole(g)
plant()

for x in range(-30, 80):
    for y in (26, 36): W.reserve[(x, y)] = 'mains'
for x in range(12, 46):
    for y in range(26, 37): W.reserve[(x, y)] = 'circuits'
# ---- the mall: robot-fed chests, an assembler between every asking chest and every giving one
def hand(g, x, y, d, name='inserter', **a): return W.add(g, name, x, y, d, **a)
def ing(recipe): return filt(*[i['name'] for i in CAT.recipe(recipe)['ingredients'] if i['type'] == 'item'][:5])
def site(g, rx, ry, d, recipe, stock, out='storage-chest', mach='assembling-machine-1', inn='inserter', product=None, build=True, lim=True, outname='inserter'):
    """one maker leaving the asking chest at rx,ry in direction d, giving into the chest 6 cells on"""
    dx, dy = D[d]; f = OPP[d]
    hand(g, rx + dx, ry + dy, f, inn, **ing(recipe))
    if build: W.add(g, mach, rx + 3 * dx, ry + 3 * dy, recipe=recipe)
    hand(g, rx + 5 * dx, ry + 5 * dy, f, outname, **(limit(product or recipe, stock) if lim else {}))
    if W.at(rx + 6 * dx, ry + 6 * dy) is None: W.add(g, out, rx + 6 * dx, ry + 6 * dy)
def mk(g, rx, ry, d, recipe, mach='assembling-machine-1'): W.add(g, mach, rx + 3 * D[d][0], ry + 3 * D[d][1], recipe=recipe)
R1, R2, R3 = (27, 2), (33, 8), (39, 2)
SITES = {  # name: (chest, side, stock)
 'stone-furnace': (R1, 'N', 20), 'copper-cable': (R1, 'E', 30), 'electronic-circuit': (R1, 'S', 20), 'iron-gear-wheel': (R1, 'W', 20),
 'lab': (R2, 'W', 1), 'automation-science-pack': (R2, 'N', 5), 'electric-mining-drill': (R2, 'E', 8), 'assembling-machine-1': (R2, 'S', 1),
 'transport-belt': (R3, 'N', 200), 'inserter': (R3, 'E', 50), 'logistic-science-pack': (R3, 'S', 40)}
def frame(g, R, **req):
    W.add(g, 'requester-chest', *R, **reqs(**req))
def mall_a():
    g = 'mall_a'
    frame(g, R1, iron_plate=20, copper_plate=30, copper_cable=30, stone=20)
    frame(g, R2, iron_plate=20, copper_plate=10, iron_gear_wheel=15, electronic_circuit=10, transport_belt=4)
    for n in ('stone-furnace', 'copper-cable', 'electronic-circuit', 'iron-gear-wheel', 'lab', 'automation-science-pack', 'electric-mining-drill', 'assembling-machine-1'):
        R, d, st = SITES[n]; site(g, *R, d, n, st, build=False)
    # the kit's ore: four furnaces round one chest
    X, Y = 23, -12
    W.add('kiln', 'requester-chest', X, Y, **reqs(iron_ore=50, copper_ore=50, coal=10))
    W.autopole(g)
    for d, ore in (('N', 'iron-ore'), ('E', 'copper-ore'), ('S', 'iron-ore'), ('W', 'copper-ore')):
        dx, dy = D[d]; hand('kiln', X + dx, Y + dy, OPP[d], **filt(ore, 'coal'))
        fx, fy = {'N': (X, Y - 2), 'E': (X + 3, Y), 'S': (X, Y + 3), 'W': (X - 2, Y)}[d]
        W.add('kiln', 'stone-furnace', fx, fy)
        ox, oy = {'N': (0, -4), 'E': (4, 0), 'S': (0, 4), 'W': (-4, 0)}[d]
        hand('kiln', X + ox, Y + oy, OPP[d]); W.add('kiln', 'storage-chest', X + ox + dx, Y + oy + dy)
    W.autopole('kiln')
mall_a()
mk('m_furnace', *R1, 'N', 'stone-furnace'); mk('m_cable', *R1, 'E', 'copper-cable'); mk('m_circuit', *R1, 'S', 'electronic-circuit')
mk('m_gear', *R1, 'W', 'iron-gear-wheel'); mk('m_lab', *R2, 'W', 'lab'); mk('m_red', *R2, 'N', 'automation-science-pack')
mk('m_drill', *R2, 'E', 'electric-mining-drill'); mk('m_asm', *R2, 'S', 'assembling-machine-1')
# labs
LR = (45, -10)
for k in range(0, 4):
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        for a in range(-1, 2):
            for b in range(-1, 2): W.reserve[(LR[0] + dx * (3 + 4 * k) + a, LR[1] + dy * (3 + 4 * k) + b)] = 'labs'
        W.reserve[(LR[0] + dx * (1 + 4 * k), LR[1] + dy * (1 + 4 * k))] = 'labs'
W.add('lab1', 'requester-chest', *LR, **reqs(automation_science_pack=20))
hand('lab1', LR[0] - 1, LR[1], 'E'); W.add('lab1', 'lab', LR[0] - 3, LR[1])
W.add('ports', 'roboport', 52, 12); W.add('ports', 'roboport', 9, 44)
W.autopole('lab1'); W.autopole('ports')
exec(open(os.path.join(HERE, 'build2.py')).read()) if os.path.exists(os.path.join(HERE, 'build2.py')) else None
if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    for g in W.groups:
        if g == 'kit': continue
        if not W.groups[g]: continue
        n = W.write(g); u = W.unpowered(g)
        print(g, n, dict(W.bill(g)) if len(sys.argv) > 1 and sys.argv[1] in (g, 'all') else '', 'UNPOWERED ' + str(u) if u and not g.startswith('m_') else '')
    print('nets', [len(v) for v in W.nets().values()])
    for n, L in W.variants.items(): open(os.path.join(HERE, 'out', n + '.fkp'), 'w').write('\n'.join(L) + '\n')
