def trim(g):
    # keep the group's own things and the standing poles they are wired to: far poles sit on ground the game may not have made yet
    W.flush(); p = os.path.join(HERE, 'out', g + '.fkp'); L = open(p).read().split('\n'); mine = set(W.groups[g])
    ws = [l for l in L if l.startswith('w ') and ({z.split('.')[0] for z in l.split()[3:5]} & mine)]; keep = mine | {z.split('.')[0] for l in ws for z in l.split()[3:5]}
    open(p, 'w').write('\n'.join([l for l in L if l and (not l.startswith(('w ', 'e ')) or l in ws or (l.startswith('e ') and l.split()[1] in keep))]) + '\n')
# ==== p32: steel off the eastern iron by asking chests; the eastern copper (3.1M at 521..557,-164..-122): seven ports in a chain, one belt, 24 electric furnaces that give to the robots
W.flush()
g4 = __import__('fk.terrain', fromlist=['load']).load(os.path.join(HERE, 'ground4.txt')); W.block |= {tuple(c) for c in g4.blocking()} | {tuple(c) for c in g4.cliffs}
g = 'steel3'
for k in range(8):
    x = 126 + 4 * k
    W.add(g, 'requester-chest', x, -56, **reqs(iron_plate=200)); hand(g, x, -55, 'N'); W.add(g, 'electric-furnace', x, -53); hand(g, x, -51, 'N', **limit('steel-plate', 3000)); W.add(g, 'passive-provider-chest', x, -50)
W.autopole(g); W.connect(g)
CY, BX = -143, 315; g = 'cu4p'; BY = -72
for x, y in ((302, -86), (330, -132), (379, -156), (428, -156), (477, -156), (526, -156)): W.add(g, 'roboport', x, y)
for x, y in ((270, -66), (292, -84), (310, -104), (322, -131), (348, -146), (377, -146), (406, -146), (433, -146), (464, -146), (493, -146), (518, -153)): W.add(g, 'big-electric-pole', x, y)
W.autopole(g); W.connect(g)
g = 'cu4'
W.belt(g, [(557, CY), (512, CY), (512, -150), (BX, -150), (BX, BY), (92, BY)])
for k in range(12):
    x = 523 + 3 * k
    W.add(g, 'electric-mining-drill', x, CY - 2, 'S'); W.add(g, 'electric-mining-drill', x, CY + 2, 'N')
    x = 93 + 3 * k
    for s_, a in ((-1, 'S'), (1, 'N')):
        hand(g, x, BY + s_, a); W.add(g, 'electric-furnace', x, BY + 3 * s_); hand(g, x, BY + 5 * s_, a, **limit('copper-plate', 12000)); W.add(g, 'passive-provider-chest', x, BY + 6 * s_)
W.autopole(g); W.connect(g); W.flush()
for n_ in ('steel3', 'cu4p', 'cu4'): trim(n_)
print({k: __import__('collections').Counter(W.ents[e]['name'] for e in W.groups[k]) for k in ('steel3', 'cu4p', 'cu4')})
job('job_belt', R4, 'S', 'transport-belt', 700, mach=A2); job('job_portf', R4, 'S', 'roboport', 7); job('job_efurn4', R4, 'E', 'electric-furnace', 32, mach=A2); job('job_bigpolec', R4, 'W', 'big-electric-pole', 16); job('job_drill', R4, 'E', 'electric-mining-drill', 26, mach=A2)
W.flush()
g = 'cufeed'      # copper from the robots onto the copper main, for the south circuit lines, whose own field is dug out
for x in (-14, -10, -6, -2): W.add(g, 'requester-chest', x, 24, **reqs(copper_plate=200)); hand(g, x, 25, 'N', 'fast-inserter')
W.autopole(g); W.connect(g); W.flush()
trim(g)
g = 'sfuel'      # the coal under the west drills is dug out: solid fuel onto the coal belt that fires the stone furnaces
for x in (24, 27): W.add(g, 'requester-chest', x, 56, **reqs(solid_fuel=100)); hand(g, x, 55, 'S')
W.autopole(g); W.connect(g); W.flush()
trim(g)
g = 'stfeed'      # eastern plates by robot into the big steel row
for x, y, d in ((-50, 70, 'W'), (-48, 70, 'E')):
    hand(g, x, y, d, 'fast-inserter'); W.add(g, 'requester-chest', x + D[d][0], y, **reqs(iron_plate=600))
W.autopole(g); W.connect(g); trim(g)
g = 'iron3'      # the rich middle of the eastern iron: a second belt that joins the first beside the patch
W.belt(g, [(305, -56), (272, -56), (272, -47)])
for k in range(10):
    x = 277 + 3 * k
    for y, d in ((-58, 'S'), (-54, 'N')):
        try: W.add(g, 'electric-mining-drill', x, y, d)
        except Clash: print('no drill', x, y)
W.autopole(g); W.connect(g); trim(g)
W.variants['pole433'] = ['fkp 3 pole433', 'e bp433 big-electric-pole 433,-146']; W.flush()
# ==== p34: production science from robots: rails, furnaces, modules, packs; each a machine between an asking and a giving chest
g = 'prod'
def cell(g, x, y, recipe, out, n, hnd='fast-inserter', **r):
    """asking chest x,y; hand; machine at x+3; hand; giving chest x+6"""
    ask_ = W.add(g, 'requester-chest', x, y, **reqs(**r)); hand(g, x + 1, y, 'W', hnd, **ing(recipe)); W.add(g, A2, x + 3, y, recipe=recipe)
    hand(g, x + 5, y, 'W', hnd, **limit(out, n)); W.add(g, 'passive-provider-chest', x + 6, y)
for i, (rc, out, n, r) in enumerate((('rail', 'rail', 1000, dict(stone=100, steel_plate=100, iron_stick=100)), ('iron-stick', 'iron-stick', 500, dict(iron_plate=100)), ('electric-furnace', 'electric-furnace', 20, dict(steel_plate=40, advanced_circuit=20, stone_brick=40)),
        ('productivity-module', 'productivity-module', 20, dict(advanced_circuit=40, electronic_circuit=40)), ('productivity-module', 'productivity-module', 20, dict(advanced_circuit=40, electronic_circuit=40)),
        ('production-science-pack', 'production-science-pack', 1000, dict(rail=200, electric_furnace=4, productivity_module=4)), ('production-science-pack', 'production-science-pack', 1000, dict(rail=200, electric_furnace=4, productivity_module=4)), ('production-science-pack', 'production-science-pack', 1000, dict(rail=200, electric_furnace=4, productivity_module=4)))):
    cell(g, 102 + 10 * (i % 3), -32 + 4 * (i // 3), rc, out, n, **r)
W.add(g, 'requester-chest', 122, -24, **reqs(stone=100)); hand(g, 123, -24, 'W'); W.add(g, 'electric-furnace', 125, -24); hand(g, 127, -24, 'W', **limit('stone-brick', 2000)); W.add(g, 'passive-provider-chest', 128, -24)
W.autopole(g); W.connect(g); trim(g)
g = 'cuport'; W.add(g, 'roboport', 102, -61); W.autopole(g); W.connect(g); trim(g)      # the copper furnaces' chests lay outside every port's logistic range
g = 'eff'
for i in range(3): cell(g, 102 + 10 * i, -16, 'efficiency-module', 'efficiency-module', 150, advanced_circuit=40, electronic_circuit=40)
W.autopole(g); W.connect(g); trim(g)
g = 'grn2'      # circuits from robots' plates: a cable machine hands straight to a circuit machine, 60 a minute a pair
W.add(g, 'roboport', 134, -86)
for cx, m in ((118, 1), (150, -1)):
    for k in range(6):
        y = -103 + 4 * k; X = lambda d: cx + m * d; w, e_ = ('W', 'E') if m == 1 else ('E', 'W')
        W.add(g, 'requester-chest', X(0), y, **reqs(copper_plate=200)); hand(g, X(1), y, w, 'fast-inserter'); W.add(g, A2, X(3), y, recipe='copper-cable')
        hand(g, X(5), y - 1, w, 'fast-inserter'); hand(g, X(5), y + 1, w, 'fast-inserter'); W.add(g, A2, X(7), y, recipe='electronic-circuit')
        hand(g, X(9), y - 1, e_, 'fast-inserter', **filt('iron-plate')); W.add(g, 'requester-chest', X(10), y - 1, **reqs(iron_plate=200)); hand(g, X(9), y + 1, w, 'fast-inserter', **limit('electronic-circuit', 6000)); W.add(g, 'passive-provider-chest', X(10), y + 1)
W.autopole(g); W.connect(g); trim(g)
job('job_asm2c', R4, 'S', 'assembling-machine-2', 40); W.flush()
job('job_fastb', R4, 'W', 'fast-inserter', 80, mach=A2); job('job_logb', R4, 'E', 'logistic-robot', 200, mach=A2); W.flush()
W.flush(); W.rm(13, 27, 35, 35); W.rm(-29, 31, -19, 57)      # the south circuit lines and the south copper smelters come down for their hands: their field is dug out
g = 'westlink'; W.connect(g); trim(g)
g = 'gears2'
for y in (-60, -56): cell(g, 88, y, 'iron-gear-wheel', 'iron-gear-wheel', 2000, hnd='inserter', iron_plate=200)
W.autopole(g); W.connect(g); trim(g)
g = 'mil'      # military packs, for the damage studies: the ship's guns spend a third of the magazines after them
cell(g, 106, -57, 'piercing-rounds-magazine', 'piercing-rounds-magazine', 400, firearm_magazine=100, steel_plate=50, copper_plate=50); cell(g, 114, -57, 'grenade', 'grenade', 100, coal=100, iron_plate=100)
cell(g, 106, -62, 'stone-wall', 'stone-wall', 200, stone_brick=100); cell(g, 114, -62, 'military-science-pack', 'military-science-pack', 1000, piercing_rounds_magazine=20, grenade=20, stone_wall=40)
W.autopole(g); W.connect(g); trim(g)
g = 'pipes2'
cell(g, 96, -56, 'pipe', 'pipe', 1000, hnd='inserter', iron_plate=200)
W.autopole(g); W.connect(g); trim(g)
job('job_acc', R4, 'E', 'accumulator', 120, mach=A2); W.flush()
job('job_act', R4, 'W', 'active-provider-chest', 10); W.flush()
g = 'coal5'      # what coal is left beside the dead drills, and robots' coal onto the coal belt north
for x, y, d in ((55, 45, 'W'), (55, 48, 'W')): W.add(g, 'electric-mining-drill', x, y, d)
W.add(g, 'electric-mining-drill', 47, 60, 'N'); W.add(g, 'passive-provider-chest', 47, 58)
for x in (43, 39): W.add(g, 'electric-mining-drill', x, 60, 'N'); W.add(g, 'passive-provider-chest', x, 58)
for y in (33, 30): W.add(g, 'requester-chest', 51, y, **reqs(coal=300)); hand(g, 52, y, 'W', 'fast-inserter')
W.autopole(g); W.connect(g); trim(g)
g = 'coalport'; W.add(g, 'roboport', 60, 57); W.autopole(g); W.connect(g); trim(g)
g = 'coale'      # the eastern coal (4.8M at 352..416,-190..-130): twelve drills, a belt beside the copper one, chests at its end (first tried with robots: 350 tiles took all of them)
W.belt(g, [(402, -157), (384, -157), (384, -151), (314, -151), (314, -73), (148, -73)])
for k in range(6):
    x = 386 + 3 * k
    for y, d in ((-155, 'N'), (-159, 'S')): W.add(g, 'electric-mining-drill', x, y, d)
for x in (148, 150, 152): hand(g, x, -74, 'S', 'fast-inserter', **limit('coal', 3000)); W.add(g, 'passive-provider-chest', x, -75)
W.autopole(g); W.connect(g); trim(g)
g = 'stone2'      # seven more drills on the near stone (200k), four electric furnaces for bricks: rails, furnaces and walls had stopped the purple and grey packs
for x in (64, 67, 70, 73): W.add(g, 'electric-mining-drill', x, -15, 'S'); W.add(g, 'passive-provider-chest', x, -13)
for x in (70, 73): W.add(g, 'electric-mining-drill', x, -11, 'N')
for x in (56, 60, 64, 68):
    W.add(g, 'requester-chest', x, -5, **reqs(stone=100)); hand(g, x, -4, 'N'); W.add(g, 'electric-furnace', x, -2); hand(g, x, 0, 'N', **limit('stone-brick', 1500)); W.add(g, 'passive-provider-chest', x, 1)
W.autopole(g); W.connect(g); trim(g)
g = 'sci2'      # more of the packs that lag, all from robots' chests round the port at 159,-39
_c = [('inserter', 400, dict(electronic_circuit=50, iron_gear_wheel=50, iron_plate=50)), ('transport-belt', 700, dict(iron_gear_wheel=50, iron_plate=50))] \
   + [('logistic-science-pack', 1000, dict(inserter=30, transport_belt=30))] * 4 + [('automation-science-pack', 1000, dict(copper_plate=50, iron_gear_wheel=50))] * 2 \
   + [('military-science-pack', 1000, dict(piercing_rounds_magazine=20, grenade=20, stone_wall=40))] * 2 + [('grenade', 200, dict(coal=100, iron_plate=50))] \
   + [('electric-furnace', 40, dict(steel_plate=40, advanced_circuit=20, stone_brick=40)), ('productivity-module', 40, dict(advanced_circuit=40, electronic_circuit=40))] \
   + [('production-science-pack', 1000, dict(rail=200, electric_furnace=4, productivity_module=4))] * 2
for i, (rc, n, r) in enumerate(_c): cell(g, 137 + 9 * (i % 5), -35 + 4 * (i // 5), rc, rc, n, **r)
W.autopole(g); W.connect(g); trim(g)
g = 'iron4'      # a third row on the eastern iron (1.26M left): eleven drills onto a belt that joins iron3's at 275,-56
W.belt(g, [(303, -64), (275, -64), (275, -57)])
for x in (284, 287, 290, 293, 296, 299): W.add(g, 'electric-mining-drill', x, -66, 'S')
x = 279
while x < 301:
    if all((x + q, -62) not in W.occ for q in (-1, 0, 1)) and x not in (281, 290): W.add(g, 'electric-mining-drill', x, -62, 'N'); x += 3
    else: x += 1
W.autopole(g); W.connect(g); trim(g)
g = 'sci3'      # blue packs stopped every study: eight more makers, seven of engines
_c = [('chemical-science-pack', 1500, dict(advanced_circuit=30, engine_unit=20, sulfur=20))] * 8 + [('engine-unit', 400, dict(steel_plate=30, iron_gear_wheel=30, pipe=60))] * 7
for i, (rc, n, r) in enumerate(_c): cell(g, 137 + 9 * (i % 5), (-60, -64, -48)[i // 5], rc, rc, n, **r)
W.autopole(g); W.connect(g); trim(g)
g = 'coalw'      # the eastern coal goes on by belt to the plastic plants: joins coal_n at 54,-19
W.path(g, (147, -73), 'W', (55, -19), 'W', pad=20); W.flush(); trim(g)
print('coalw', __import__('collections').Counter(W.ents[k]['name'] for k in W.groups[g]))
# ==== a second steam plant at the eastern coal: ten boilers, twenty engines (18 MW), its own eight drills, water from the lake at y=-222
g = 'steame'; B = 350
best = (394, -220)      # read off the live map: the lake's south shore
W.add(g, 'offshore-pump', *best, 'N')
W.belt(g, [(403, -146), (381, -146)]); W.path(g, (380, -146), 'W', (B + 1, -145), 'W', pad=6); W.belt(g, [(B, -145), (B, -129)])
for k in range(8): W.add(g, 'electric-mining-drill', 381 + 3 * k, -148, 'S')
for k in range(5):
    y = -142 + 3 * k
    for m, a, b in ((1, 'W', 'E'), (-1, 'E', 'W')):
        hand(g, B + m, y, a); W.add(g, 'boiler', B + 2 * m, y, b); W.add(g, 'steam-engine', B + 6 * m, y, b); W.add(g, 'steam-engine', B + 11 * m, y, b)
ug = lambda x, y, d: W.add(g, 'pipe-to-ground', x, y, d)
W.add(g, 'pipe', B + 2, -144); ug(B + 1, -144, 'E'); ug(B - 1, -144, 'W'); W.add(g, 'pipe', B - 2, -144)
W.add(g, 'pipe', B + 3, -144); ug(B + 4, -144, 'W'); ug(B + 14, -144, 'E'); W.path(g, (best[0], best[1] + 1), 'S', (B + 15, -144), 'W', kind='pipe', pad=20)
W.autopole(g); W.connect(g); W.flush(); trim(g)
print('steame', __import__('collections').Counter(W.ents[k]['name'] for k in W.groups[g]), W.unpowered(g))
job('job_opump', R4, 'W', 'offshore-pump', 1); W.flush()
# ==== the north iron (2.9M at 136..174,-319..-296): four ports, big poles, 24 drills, one belt, 24 electric furnaces that give to the robots
g5 = __import__('fk.terrain', fromlist=['load']).load(os.path.join(HERE, 'ground5.txt')); W.block |= {tuple(c) for c in g5.blocking()} | {tuple(c) for c in g5.cliffs}
g = 'fe5p'
for x, y in ((158, -132), (170, -180), (170, -228), (170, -276)): W.add(g, 'roboport', x, y)
for x, y in ((160, -104), (180, -118), (180, -146), (180, -174), (180, -202), (180, -230), (180, -258), (180, -286), (180, -308)): W.add(g, 'big-electric-pole', x, y)
W.autopole(g); W.connect(g); W.flush(); trim(g)
g = 'fe5'
W.belt(g, [(138, -311), (176, -311), (176, -112), (118, -112)])
for k in range(12):
    x = 139 + 3 * k
    W.add(g, 'electric-mining-drill', x, -313, 'S'); W.add(g, 'electric-mining-drill', x, -309, 'N')
    x = 119 + 3 * k
    for s_, a in ((-1, 'S'), (1, 'N')):
        hand(g, x, -112 + s_, a); W.add(g, 'electric-furnace', x, -112 + 3 * s_); hand(g, x, -112 + 5 * s_, a, **limit('iron-plate', 12000)); W.add(g, 'passive-provider-chest', x, -112 + 6 * s_)
W.autopole(g); W.connect(g); W.flush(); trim(g)
print({k: dict(__import__('collections').Counter(W.ents[e]['name'] for e in W.groups[k])) for k in ('fe5p', 'fe5')}, W.unpowered('fe5'))
g = 'lakeport'; W.add(g, 'roboport', 398, -196); W.autopole(g); W.connect(g); W.flush(); trim(g); print('lakeport', [(W.ents[k]['name'], W.ents[k]['x'], W.ents[k]['y']) for k in W.groups[g]])
g = 'cu5'      # a second row on the eastern copper: joins the belt at 512,-150 from the north, so each row has a lane
W.belt(g, [(554, -152), (512, -152), (512, -151)])
for k in range(8):
    x = 531 + 3 * k; W.add(g, 'electric-mining-drill', x, -154, 'S')
    if all((x + q, -149) not in W.occ for q in (-1, 0, 1)): W.add(g, 'electric-mining-drill', x, -150, 'N')
W.autopole(g); W.connect(g); W.flush(); trim(g)
g = 'sci4'      # gears, inserters: what red and green waited for
_c = [('iron-gear-wheel', 2000, dict(iron_plate=200))] * 3 + [('inserter', 400, dict(electronic_circuit=50, iron_gear_wheel=50, iron_plate=50))] * 2 + [('automation-science-pack', 1000, dict(copper_plate=50, iron_gear_wheel=50))] * 3
for i, (rc, n, r) in enumerate(_c): cell(g, 137 + 9 * (i % 5), (-68, -23)[i // 5], rc, rc, n, **r)
W.autopole(g); W.connect(g); W.flush(); trim(g)
g = 'eeu2'      # electric engines, for robot frames and yellow packs: two more on the lubricant pipe
for x in (28, 33):
    W.add(g, A2, x, -58, 'N', recipe='electric-engine-unit'); W.add(g, 'requester-chest', x, -55, **reqs(engine_unit=20, electronic_circuit=40)); hand(g, x, -56, 'S'); hand(g, x + 1, -56, 'N', **limit('electric-engine-unit', 400)); W.add(g, 'passive-provider-chest', x + 1, -55)
W.autopole(g); W.connect(g); W.flush(); trim(g)
g = 'sci5'
_u = dict(processing_unit=10, low_density_structure=15, flying_robot_frame=5)
for x, y, rc, n, r in ((164, -23, 'utility-science-pack', 1000, _u), (173, -23, 'utility-science-pack', 1000, _u), (140, -19, 'utility-science-pack', 1000, _u), (151, -19, 'flying-robot-frame', 100, dict(steel_plate=20, battery=20, electronic_circuit=30, electric_engine_unit=10))): cell(g, x, y, rc, rc, n, **r)
W.autopole(g); W.connect(g); W.flush(); trim(g)
g = 'ports6'      # charging places where robots queued
for x, y in ((112, -86), (112, -100), (88, -50), (128, -44), (164, -72), (72, -56), (100, -18)):
    for dx, dy in ((0, 0), (2, 0), (0, 2), (-2, 0), (0, -2), (4, 0), (0, 4), (-4, 0), (0, -4), (4, 4), (-4, -4), (6, 0), (0, 6), (8, 0), (0, 8)):
        try: W.add(g, 'roboport', x + dx, y + dy); break
        except Clash: pass
W.autopole(g); W.connect(g); W.flush(); trim(g); print('ports6', [(W.ents[k]['x'], W.ents[k]['y']) for k in W.groups[g] if W.ents[k]['name'] == 'roboport'])
g = 'boilcoal'      # a branch of the eastern coal belt to the boilers' own belt: the solid fuel they burnt is oil that plastic wants
W.rm(70, -20, 70, -20); W.add(g, 'splitter', 70, -21, 'W')
W.path(g, (69, -21), 'W', (46, 55), 'N', pad=40); W.autopole(g); W.connect(g); W.flush(); trim(g)
print('boilcoal', __import__('collections').Counter(W.ents[k]['name'] for k in W.groups[g]))
# ==== coal liquefaction beside the eastern coal belt: crude is what every plastic waits for (11 wells near their floor), coal is plenty
g = 'liq'; NETS = {}
def port(net, *cs):
    for x, y in cs: W.add(g, 'pipe', x, y); NETS.setdefault(net, set()).add((x, y))
def _cand(net):
    o = set()
    for x, y in NETS[net]:
        for dx, dy in D.values():
            c = (x + dx, y + dy)
            if c in W.occ or c in W.block or c in W.reserve: continue
            if all((c[0] + ex, c[1] + ey) in NETS[net] or not W.at(c[0] + ex, c[1] + ey) or not any(w in W.at(c[0] + ex, c[1] + ey)['name'] for w in ('pipe', 'tank')) for ex, ey in D.values()): o.add(c)
    return o
def _from(net, c):      # headings that leave the net's own pipe into cell c
    return [d for d, (dx, dy) in D.items() if (c[0] - dx, c[1] - dy) in NETS[net] and (W.at(c[0] - dx, c[1] - dy) or {}).get('name') == 'pipe']
def link(a, b, k=6, pad=14):
    A, B = _cand(a), _cand(b); pr = sorted(((abs(p[0] - q[0]) + abs(p[1] - q[1]), p, q) for p in A for q in B))[:k * k * 4]; best = None
    for dd, p, q in pr[::4] if len(pr) > 40 else pr:
        if best and dd >= len(best): continue
        r = None
        for da in _from(a, p)[:1]:
            try: r = W.path(g, p, da, q, 'N' if da != 'S' else 'S', kind='pipe', pad=pad, dry=True)
            except Clash: pass
        if r and len({q_[1:3] for q_ in r}) == len(r) and (best is None or len(r) < len(best)): best = r
    if best is None: raise Clash(f'no pipe {a}-{b} {len(A)} {len(B)}')
    bd_ = {}
    for q_ in best:      # a path may come back over its own cell to dive: the dive wins
        if q_[0] != 'pipe' or q_[1:3] not in bd_: bd_[q_[1:3]] = q_
    for nm, x, y, d, a_ in bd_.values():
        if (x, y) in W.occ: continue
        if nm == 'pipe': W.add(g, nm, x, y); NETS[a].add((x, y))
        else: W.add(g, nm, x, y, OPP[d] if a_['ug'] == 'in' else d)
    NETS[a] |= NETS[b]; NETS[b] = NETS[a]
for y, yh in ((-36, -36), (-20, -22)): W.add(g, 'oil-refinery', 86, y, recipe='coal-liquefaction'); hand(g, 83, yh, 'W', 'fast-inserter')
hand(g, 83, -30, 'W'); W.add(g, 'boiler', 84, -30, 'E')
port('steam', (86, -30), (87, -30), (87, -31), (87, -32), (87, -33)); port('st2', (87, -17))
port('h1', (84, -39)); port('h1i', (85, -33)); port('h2', (84, -23)); port('h2i', (85, -17))
port('l1', (86, -39), (86, -40)); port('l2', (86, -23), (86, -24)); port('g1', (88, -39)); port('g2', (88, -23)); port('wb', (84, -28))
HC = W.add(g, 'chemical-plant', 94, -34, recipe='heavy-oil-cracking', **when('heavy-oil', 8000)); port('wh', (93, -36)); port('hh', (95, -36)); port('lh', (93, -32))
for i, x in enumerate((93, 98)):
    W.add(g, 'chemical-plant', x, -25, recipe='light-oil-cracking'); port('w0', (x - 1, -27), (x - 1, -28)); W.add(g, 'pipe-to-ground', x + 1, -27, 'S'); W.add(g, 'pipe-to-ground', x + 1, -30, 'N'); port('gc0', (x - 1, -23))
port('w0', *[(x, -29) for x in range(92, 98)]); port('lc0', *[(x, -31) for x in range(93, 100)]); port('gc0', *[(x, -23) for x in range(93, 97)]); NETS['lc0'].add((93, -32)); NETS['lh'] = NETS['lc0']
TH2 = W.add(g, 'storage-tank', 102, -34); W.wire(TH2, HC, 'red'); port('ht', (101, -36))
for c in ((84, -32), (95, -32), (99, -23), (103, -32), (100, -33), (104, -35)): W.reserve[c] = 'liq'      # openings that stay shut
def _flood(x, y):
    seen = {(x, y)}; st = [(x, y)]
    while st:
        c = st.pop()
        for dx, dy in D.values():
            n = (c[0] + dx, c[1] + dy)
            if n not in seen and W.at(*n) and W.at(*n)['name'] == 'pipe': seen.add(n); st.append(n)
    return seen
NETS['HOMEh'] = _flood(34, -30); NETS['HOMEg'] = _flood(61, -30); NETS['HOMEw'] = _flood(40, -37)
print({k: len(v) for k, v in NETS.items() if 'HOME' in k})
# the routes were found once by link() over shuffled orders (`git log` has the search); the found pipes are kept in liq_routed.fkp
NETS['h1'] |= NETS['HOMEh']
for l_ in open(os.path.join(HERE, 'liq_routed.fkp')):
    q_ = l_.split()
    if l_.startswith('e liq/') and q_[2] in ('pipe', 'pipe-to-ground'):
        x, y = map(int, q_[3].split(','))
        if (x, y) not in W.occ: W.add(g, q_[2], x, y, q_[4] if len(q_) > 4 and q_[4] in D else 'N')
def _all(x, y):      # every plain pipe of the net at x,y, through dives
    seen = {(x, y)}; st = [(x, y)]
    while st:
        c = st.pop(); e = W.at(*c)
        for d, (dx, dy) in D.items():
            if e['name'] == 'pipe-to-ground' and d != e['d']:
                if d == OPP[e['d']]:
                    for i in range(1, 11):
                        n = (c[0] + dx * i, c[1] + dy * i); f = W.at(*n)
                        if f and f['name'] == 'pipe-to-ground' and f['d'] in (d, OPP[d]):
                            if f['d'] == d and n not in seen: seen.add(n); st.append(n)
                            break
                continue
            n = (c[0] + dx, c[1] + dy); f = W.at(*n)
            if f and n not in seen and (f['name'] == 'pipe' or f['name'] == 'pipe-to-ground' and f['d'] == OPP[d]): seen.add(n); st.append(n)
    return {c for c in seen if W.at(*c)['name'] == 'pipe'}
NETS['l1'] = _all(86, -39); print('light', len(NETS['l1']))
W.autopole(g); W.connect(g); W.flush(); trim(g)
print('liq', __import__('collections').Counter(W.ents[k]['name'] for k in W.groups[g]), W.unpowered(g))
g = 'steel4'      # the north iron stands full while steel holds rails, furnaces, light frames and packs: electric steel beside it, by robots
_n = 0
for y in (-142, -133, -124):
    for x in range(136, 182, 3):
        cs = [(x + i, y + j) for i in (-1, 0, 1) for j in (2, 3, 4)] + [(x, y + j) for j in (0, 1, 5, 6)] + [(x + 1, y), (x + 1, y + 6)]
        if _n >= 20 or any(c in W.occ or c in W.block for c in cs): continue
        W.add(g, 'requester-chest', x, y, **reqs(iron_plate=200)); hand(g, x, y + 1, 'N', 'fast-inserter'); W.add(g, 'electric-furnace', x, y + 3); hand(g, x, y + 5, 'N', **limit('steel-plate', 4000)); W.add(g, 'passive-provider-chest', x, y + 6); _n += 1
W.autopole(g); W.connect(g); W.flush(); trim(g); print('steel4', _n, W.unpowered(g))
g = 'stone3'      # drills on the ore left between the worked-out ones (their nine drills were taken up): places picked off the live map
for x, y, d in ((63, -14, 'N'), (65, -10, 'E'), (60, -11, 'E')):
    W.rm(x - 1, y - 1, x + 1, y + 1); W.rm(x + 2 * D[d][0], y + 2 * D[d][1], x + 2 * D[d][0], y + 2 * D[d][1])
    W.add(g, 'electric-mining-drill', x, y, d); W.add(g, 'passive-provider-chest', x + 2 * D[d][0], y + 2 * D[d][1])
W.autopole(g); W.connect(g); W.flush(); trim(g); print('stone3', W.unpowered(g))
g = 'rf8'      # rocket fuel, what every flight waits for: eight makers on the light oil of the liquefiers
for x in (87, 91, 95, 99):
    for s_ in (1, -1):      # above and below one pipe at y=-7
        y = -7 - 2 * s_ if s_ == 1 else -5
        W.add(g, A2, x, y, 'S' if s_ == 1 else 'N', recipe='rocket-fuel')
        a, b = ('S', 'N') if s_ == 1 else ('N', 'S')
        W.add(g, 'requester-chest', x - 1, y - 3 * s_, **reqs(solid_fuel=40)); hand(g, x - 1, y - 2 * s_, 'N' if s_ == 1 else 'S'); hand(g, x + 1, y - 2 * s_, 'S' if s_ == 1 else 'N', **limit('rocket-fuel', 1000)); W.add(g, 'passive-provider-chest', x + 1, y - 3 * s_)
NETS['rf'] = set(); port('rf', *[(x, -7) for x in range(87, 100)]); link('l1', 'rf', k=6, pad=20)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('rf8', W.unpowered(g))
# ==== the western stone (118,000 at -108..-98,-190..-177): three ports, big poles, drills that drop into electric furnaces (bricks) or chests (stone); robots carry
g = 'stw'
_O = {}
for l_ in open(os.path.join(HERE, 'stone_west.txt')): q_ = l_.split(); _O[tuple(map(int, q_[0].split(',')))] = int(q_[1])
for x, y in ((-40, -128), (-88, -166)): W.add(g, 'roboport', x, y)
for x, y in ((-14, -100), (-32, -118), (-52, -134), (-72, -150), (-82, -166), (-94, -172)): W.add(g, 'big-electric-pole', x, y)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('stw', [(W.ents[k]['x'], W.ents[k]['y']) for k in W.groups[g]], W.unpowered(g))
g = 'stw2'; _left = dict(_O); _k = 0
while _k < 12:
    best = None
    for x in range(-116, -90):
        for y in range(-196, -170):
            body = [(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
            if any(c in W.occ or c in W.block for c in body): continue
            a = sum(_left.get((x + i, y + j), 0) for i in range(-2, 3) for j in range(-2, 3))
            if best and a <= best[0]: continue
            for d, (dx, dy) in D.items():
                fc = (x + 3 * dx, y + 3 * dy)
                more = [(fc[0] + i, fc[1] + j) for i in (-1, 0, 1) for j in (-1, 0, 1)] + [(x + 5 * dx, y + 5 * dy), (x + 6 * dx, y + 6 * dy)] if _k % 3 else [(x + 2 * dx, y + 2 * dy)]
                if any(c in W.occ or c in W.block for c in more): continue
                w = sum(_left.get(c, 0) for c in more)
                if best is None or a - .1 * w > best[0]: best = (a - .1 * w, x, y, d)
    if not best or best[0] < 2000: break
    a, x, y, d = best; dx, dy = D[d]; W.add(g, 'electric-mining-drill', x, y, d); _k += 1
    if (_k - 1) % 3: W.add(g, 'electric-furnace', x + 3 * dx, y + 3 * dy); hand(g, x + 5 * dx, y + 5 * dy, OPP[d]); W.add(g, 'passive-provider-chest', x + 6 * dx, y + 6 * dy)
    else: W.add(g, 'passive-provider-chest', x + 2 * dx, y + 2 * dy)
    for i in range(-2, 3):
        for j in range(-2, 3):
            if (x + i, y + j) in _left: _left[x + i, y + j] *= .4
W.autopole(g); W.connect(g); W.flush(); trim(g); print('stw2', _k, dict(__import__('collections').Counter(W.ents[k]['name'] for k in W.groups[g])), W.unpowered(g))
# ==== uranium at 418..446,96..120: one drill with acid out of barrels opens uranium processing, and behind it the nuclear techs that want no purple and no grey
g6 = __import__('fk.terrain', fromlist=['load']).load(os.path.join(HERE, 'ground6.txt')); W.block |= {tuple(c) for c in g6.blocking()} | {tuple(c) for c in g6.cliffs}
def near(g, name, x, y, r=5):
    for a, b in sorted(((i, j) for i in range(-r, r + 1) for j in range(-r, r + 1)), key=lambda q: q[0] ** 2 + q[1] ** 2):
        try: return W.add(g, name, x + a, y + b)
        except Clash: pass
    raise Clash(f'no room for {name} near {x},{y}')
g = 'uport'
for x, y in ((298, -1), (339, 37), (380, 75), (409, 102)): near(g, 'roboport', x, y, 3)
for k in range(1, 9): near(g, 'big-electric-pole', 270 + round(17.2 * k), -38 + round(17.6 * k), 2)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('uport', [(W.ents[k]['name'][:4], W.ents[k]['x'], W.ents[k]['y']) for k in W.groups[g]], W.unpowered(g))
g = 'uran'
W.add(g, 'requester-chest', 424, 96, **reqs(sulfuric_acid_barrel=5)); hand(g, 424, 97, 'N'); W.add(g, A2, 424, 99, 'N', recipe='empty-sulfuric-acid-barrel'); W.add(g, 'pipe', 424, 101); W.add(g, 'pipe', 424, 102)
W.add(g, 'electric-mining-drill', 424, 104, 'S'); W.add(g, 'passive-provider-chest', 424, 106); hand(g, 426, 99, 'W', **ing('barrel') if False else {}); W.add(g, 'passive-provider-chest', 427, 99)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('uran', W.unpowered(g))
g = 'mil2'      # magazines: grey packs and the ship had emptied the one maker
for i, (rc, n, r) in enumerate((('firearm-magazine', 1000, dict(iron_plate=100)), ('firearm-magazine', 1000, dict(iron_plate=100)), ('piercing-rounds-magazine', 400, dict(firearm_magazine=20, copper_plate=50, steel_plate=20)), ('piercing-rounds-magazine', 400, dict(firearm_magazine=20, copper_plate=50, steel_plate=20)))): cell(g, 84 + 9 * (i % 3), 3 + 4 * (i // 3), rc, rc, n, **r)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('mil2', W.unpowered(g))
g = 'coal6'      # a second row on the eastern coal, joining the belt from the south: boilers and liquefiers had run it dry
W.belt(g, [(404, -138), (379, -138)]); 
for bx in (382, 381, 380, 379, 378, 375, 374, 372):      # over the coal belt and down into it: the copper belt lies along its south side
    try: W.path(g, (378, -138), 'W', (bx, -152), 'W', pad=20); W.rm(bx - 1, -151, bx - 1, -151); W.add(g, 'splitter', bx - 1, -152, 'W'); print('joins at', bx); break
    except Clash: pass
_n = 0
for k in range(8):
    for y, d in ((-140, 'S'), (-136, 'N')):
        try: W.add(g, 'electric-mining-drill', 382 + 3 * k, y, d); _n += 1
        except Clash as e_: print('no drill', 382 + 3 * k, y, e_)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('coal6', _n, W.unpowered(g))
g = 'stone4'      # a port for the chests of stone3, which stood outside every port's reach, and five more drills around the coal belt
near(g, 'roboport', 77, -13, 4)
for x, y, d in ((66, -18, 'S'), (58, -18, 'E'), (70, -7, 'N'), (66, -22, 'N'), (72, -22, 'N')):
    try: W.add(g, 'electric-mining-drill', x, y, d); W.add(g, 'passive-provider-chest', x + 2 * D[d][0], y + 2 * D[d][1])
    except Clash as e_: print('stone4', e_)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('stone4', W.unpowered(g))
g = 'adv3'      # twelve more makers of advanced circuits from robots' chests: with the liquefiers plastic was no longer the narrow place
W.add(g, 'roboport', 103, 17)
for i in range(12): cell(g, (84, 93, 110)[i % 3], 12 + 4 * (i // 3), 'advanced-circuit', 'advanced-circuit', 4000, plastic_bar=30, copper_cable=60, electronic_circuit=30)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('adv3', W.unpowered(g))
g = 'steame2'      # the eastern plant made twice as long: ten more boilers, twenty more engines, more drills on its belt (a blackout at 141.9h: 52 MW asked of 59)
B = 350; _K = 4; W.belt(g, [(B, -128), (B, -129 + 3 * _K)]); _n = 0
for k in range(5, 5 + _K):
    y = -142 + 3 * k
    for m, a, b in ((-1, 'E', 'W'),):      # a cliff on the east side
        hand(g, B + m, y, a); W.add(g, 'boiler', B + 2 * m, y, b); W.add(g, 'steam-engine', B + 6 * m, y, b); W.add(g, 'steam-engine', B + 11 * m, y, b)
for k in range(10):
    try: W.add(g, 'electric-mining-drill', 382 + 3 * k, -144, 'N'); _n += 1
    except Clash as e_: print(e_)
W.belt(g, [(407, -146), (404, -146)]) if all((x, -146) not in W.occ for x in range(404, 408)) else None
W.autopole(g); W.connect(g); W.flush(); trim(g); print('steame2', _n, W.unpowered(g))
g = 'cab3'      # copper cable for the new circuit makers
for x in (84, 93, 110): cell(g, x, 28, 'copper-cable', 'copper-cable', 4000, copper_plate=200)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('cab3', W.unpowered(g))
# ==== the great western stone (1.3M at -255..-222,-238..-205): four ports on from the first western ones (which also bring in three chests that stood out of reach)
_g7 = __import__('fk.terrain', fromlist=['load']).load(os.path.join(HERE, 'ground7.txt')); W.block |= {tuple(c) for c in _g7.blocking()} | {tuple(c) for c in _g7.cliffs}
g = 'stwp'
for x, y in ((-124, -196), (-170, -204), (-214, -212), (-250, -214)): near(g, 'roboport', x, y, 4)
for x, y in ((-112, -194), (-140, -190), (-168, -195), (-196, -200), (-223, -206), (-242, -204)): near(g, 'big-electric-pole', x, y, 1)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('stwp', [(W.ents[k]['name'][:4], W.ents[k]['x'], W.ents[k]['y']) for k in W.groups[g]], W.unpowered(g))
g = 'stw3'; _left = {tuple(c): 3000 for c in _g7.resources['stone'] if c[0] < -200}; _k = 0; _lay = []
while _k < 14:
    best = None
    for x in range(-262, -218):
        for y in range(-234, -200):
            if (x, y) not in _left or any((x + i, y + j) in W.occ or (x + i, y + j) in W.block for i in (-1, 0, 1) for j in (-1, 0, 1)): continue
            a = sum(_left.get((x + i, y + j), 0) for i in range(-2, 3) for j in range(-2, 3))
            if best and a <= best[0]: continue
            for d, (dx, dy) in D.items():
                fc = (x + 3 * dx, y + 3 * dy)
                more = [(fc[0] + i, fc[1] + j) for i in (-1, 0, 1) for j in (-1, 0, 1)] + [(x + 5 * dx, y + 5 * dy), (x + 6 * dx, y + 6 * dy)] if _k % 2 else [(x + 2 * dx, y + 2 * dy)]
                if any(c in W.occ or c in W.block for c in more) or not all(-268 < c[0] < -190 and -236 < c[1] < -188 for c in more): continue
                best = (a, x, y, d); break
    if not best or best[0] < 20000: break
    a, x, y, d = best; dx, dy = D[d]; W.add(g, 'electric-mining-drill', x, y, d); _k += 1
    if (_k - 1) % 2: W.add(g, 'electric-furnace', x + 3 * dx, y + 3 * dy); hand(g, x + 5 * dx, y + 5 * dy, OPP[d]); W.add(g, 'passive-provider-chest', x + 6 * dx, y + 6 * dy)
    else: W.add(g, 'passive-provider-chest', x + 2 * dx, y + 2 * dy)
    for i in range(-2, 3):
        for j in range(-2, 3):
            if (x + i, y + j) in _left: _left[x + i, y + j] *= .3
W.autopole(g); W.connect(g); W.flush(); trim(g); print('stw3', _k, dict(__import__('collections').Counter(W.ents[k]['name'] for k in W.groups[g])), W.unpowered(g))
g = 'cu6'      # the middle of the eastern copper, which no drill had reached: the first two rows had dug out 21 of their 37 places
W.belt(g, [(554, -135), (512, -135), (512, -142)]); _n = 0
for k in range(9):
    for y, d in ((-137, 'S'), (-133, 'N')):
        try: W.add(g, 'electric-mining-drill', 528 + 3 * k, y, d); _n += 1
        except Clash as e_: print('cu6', e_)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('cu6', _n, W.unpowered(g))
g = 'fe6'      # the north iron's richest ground, above the first row: 22 drills, a belt of their own, 24 electric furnaces, a port over them
W.belt(g, [(138, -319), (178, -319)])
_n = 0
for k in range(11):
    for y, d in ((-321, 'S'), (-317, 'N')):
        try: W.add(g, 'electric-mining-drill', 139 + 3 * k, y, d); _n += 1
        except Clash as e_: print('fe6', e_)
W.rm(178, -319, 178, -319); W.path(g, (178, -319), 'E', (152, -158), 'W', pad=12); W.belt(g, [(151, -158), (114, -158)]); near(g, 'roboport', 125, -148, 4)
_f = 0
for k in range(12):
    x = 115 + 3 * k
    for s_, a in ((-1, 'S'), (1, 'N')):
        try: hand(g, x, -158 + s_, a); W.add(g, 'electric-furnace', x, -158 + 3 * s_); hand(g, x, -158 + 5 * s_, a, **limit('iron-plate', 5000)); W.add(g, 'passive-provider-chest', x, -158 + 6 * s_); _f += 1
        except Clash as e_: print('fe6', e_)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('fe6', _n, _f, dict(__import__('collections').Counter(W.ents[k]['name'] for k in W.groups[g])), W.unpowered(g))
g = 'fe7'      # and a third row below, that fills the first belt up again (8 of its 24 drills are dug out)
W.belt(g, [(141, -303), (175, -303)]); _n = 0
for k in range(6):
    for y, d in ((-305, 'S'), (-301, 'N')):
        try: W.add(g, 'electric-mining-drill', 144 + 3 * k, y, d); _n += 1
        except Clash as e_: print('fe7', e_)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('fe7', _n, W.unpowered(g))
g = 'prod3'      # purple packs twice over: rails, furnaces, modules, three more makers
_c = [('rail', 2000, dict(stone=100, steel_plate=100, iron_stick=100)), ('electric-furnace', 40, dict(steel_plate=40, advanced_circuit=20, stone_brick=40)), ('productivity-module', 20, dict(advanced_circuit=40, electronic_circuit=40))] \
   + [('production-science-pack', 5000, dict(rail=200, electric_furnace=4, productivity_module=4))] * 3
for i, (rc, n, r) in enumerate(_c): cell(g, (84, 93, 110)[i % 3], 32 + 4 * (i // 3), rc, rc, n, **r)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('prod3', W.unpowered(g))
job('job_ugb', R4, 'S', 'underground-belt', 10); W.flush()
g = 'nuke'      # the kit's reactor (two exchangers, four turbines still stand) lit again: a centrifuge maker, two centrifuges, a maker of fuel cells
cell(g, 84, 40, 'centrifuge', 'centrifuge', 1, steel_plate=100, iron_gear_wheel=100, advanced_circuit=100, concrete=100)
for x in (93, 110):
    W.add(g, 'requester-chest', x, 40, **reqs(uranium_ore=100)); hand(g, x + 1, 40, 'W', 'fast-inserter'); W.add(g, 'centrifuge', x + 3, 40, recipe='uranium-processing'); hand(g, x + 5, 40, 'W'); W.add(g, 'passive-provider-chest', x + 6, 40)
cell(g, 119, 12, 'uranium-fuel-cell', 'uranium-fuel-cell', 100, iron_plate=50, uranium_235=2, uranium_238=40)
W.rm(-16, -14, -16, -14); W.add(g, 'requester-chest', -16, -14, **reqs(uranium_fuel_cell=5))
W.autopole(g); W.connect(g); W.flush(); trim(g); print('nuke', W.unpowered(g))
W.rm(512, -151, 512, -151)      # cu5 met the main head-on at 512,-150 and left it one lane; its row is nearly dug out
# ==== three more uranium drills in the row; acid goes through from drill to drill. Their chests are requester chests that ask for nothing with "trash unrequested" set by lua/trash.lua (no provider chests were in stock)
g = 'uran2'
for x in (421, 427, 430): W.add(g, 'electric-mining-drill', x, 104, 'S'); W.add(g, 'requester-chest', x, 106)
W.autopole(g); W.connect(g); W.flush(); trim(g); print('uran2', W.unpowered(g))
