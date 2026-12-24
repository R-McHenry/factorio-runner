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

# ==== p14: the kit's fuel cells are spent: a coal steam plant on the smelters' coal belt, twelve boilers, the six kit turbines and twelve steam engines
W.flush()
g = 'steam'; B = 20
W.rm(B + 1, 54, B + 1, 54); W.add(g, 'splitter', B + 1, 54, 'W', output_priority='left')
W.belt(g, [(B, 55), (B, 75)])
for k in range(6):
    y = 59 + 3 * k
    hand(g, B + 1, y, 'W'); W.add(g, 'boiler', B + 2, y, 'E'); W.add(g, 'steam-turbine', B + 6, y, 'E')
    hand(g, B - 1, y, 'E'); W.add(g, 'boiler', B - 2, y, 'W'); W.add(g, 'steam-engine', B - 6, y, 'W'); W.add(g, 'steam-engine', B - 11, y, 'W')
ug = lambda x, y, d: W.add(g, 'pipe-to-ground', x, y, d)
W.add(g, 'pipe', B + 2, 57); ug(B + 1, 57, 'E'); ug(B - 1, 57, 'W'); W.add(g, 'pipe', B - 2, 57)      # water to the first boiler of each side
W.add(g, 'pipe', -33, -7); ugline(g, -33, -6, -33, 21); ugline(g, -33, 22, 5, 22); ugline(g, 5, 23, 5, 56); ugline(g, 5, 57, B - 3, 57)
W.autopole(g); W.connect(g)
print('steam', __import__('collections').Counter(W.ents[k]['name'] for k in W.groups[g]))
job('job_boil', R4, 'E', 'boiler', 12); job('job_seng', R4, 'S', 'steam-engine', 12)
W.variants['kitport'] = ['fkp 3 kitport', 'e kp1 roboport 8,8']        # the kit's first port, put back after it was lent to the north
W.flush()
p = os.path.join(HERE, 'out', 'steam.fkp'); L = [l for l in open(p) if 'oil2/' not in l]; open(p, 'w').writelines(L)   # the oil field's far poles are none of its business
# ==== p21: the west furnaces give the circuit lines copper whatever the whole stock is; the acid plant asks for its iron
W.flush()
g = 'fix21'
for k in range(7): W.rm(22, -105 + 3 * k, 22, -105 + 3 * k); hand(g, 22, -105 + 3 * k, 'E')
W.rm(21, -41, 21, -41); W.add(g, 'requester-chest', 21, -41, **reqs(iron_plate=100))
W.flush()
p = os.path.join(HERE, 'out', 'fix21.fkp'); L = [l for l in open(p) if 'oil2/' not in l]; open(p, 'w').writelines(L)
# ==== p22: eight more red circuit makers round two asking chests in the east
W.flush()
g = 'reds2'
for R in ((75, -54), (75, -36)):
    frame(g, R, copper_cable=200, electronic_circuit=100, plastic_bar=100, copper_plate=100)
    site(g, *R, 'N', 'copper-cable', 2000, mach=A2, inn='fast-inserter', out='passive-provider-chest', outname='fast-inserter')
    for d in 'SEW': site(g, *R, d, 'advanced-circuit', 2000, mach=A2, inn='fast-inserter', out='passive-provider-chest')
W.autopole(g); W.connect(g); W.flush()
p = os.path.join(HERE, 'out', 'reds2.fkp'); L = [l for l in open(p) if 'oil2/' not in l]; open(p, 'w').writelines(L)
# ==== p24: utility packs: two frame makers and two pack makers round one asking chest
W.flush()
g = 'utility'; R12 = (57, -54)
frame(g, R12, steel_plate=20, battery=20, electronic_circuit=30, electric_engine_unit=20, flying_robot_frame=20, processing_unit=30, low_density_structure=40)
for d in 'WE': site(g, *R12, d, 'flying-robot-frame', 60, mach=A2, out='passive-provider-chest')
for d in 'NS': site(g, *R12, d, 'utility-science-pack', 1000, mach=A2, out='passive-provider-chest')
W.autopole(g); W.connect(g); W.flush()
p = os.path.join(HERE, 'out', 'utility.fkp'); L = [l for l in open(p) if 'oil2/' not in l]; open(p, 'w').writelines(L)
W.variants['padstore'] = ['fkp 3 padstore'] + [f'e ps{i} storage-chest {x},{y}' for i, (x, y) in enumerate(((50, -73), (50, -72), (51, -73), (51, -72)))]
W.flush()
job('job_pump', R4, 'S', 'pump', 2, mach=A2)
W.flush()
# ==== p28: the coal by the steam belt is dug out: solid fuel out of the south-east oil heats the boilers
W.flush()
g = 'solid'
for c in [c for c, v in W.reserve.items() if v == 'chem' or v == 'pipes']: W.reserve.pop(c)
for x in (18, 22, 33, 37):
    W.add(g, 'chemical-plant', x, -24, 'N', recipe='solid-fuel-from-light-oil')
    for s_ in (-1, 1):
        if x + s_ != 34: dive(g, x + s_, -31, -26)      # in column 34 the cracker's gas dives already: a pair there joined light oil to the gas
    hand(g, x, -22, 'N', **limit('solid-fuel', 2000)); W.add(g, 'passive-provider-chest', x, -21)
W.add(g, 'requester-chest', 18, 55, **reqs(solid_fuel=200)); hand(g, 19, 55, 'W', 'fast-inserter')
W.add(g, 'requester-chest', 18, 56, **reqs(rocket_fuel=40)); hand(g, 19, 56, 'W')
W.autopole(g); W.connect(g); W.flush()
p = os.path.join(HERE, 'out', 'solid.fkp'); L = [l for l in open(p) if 'oil2/' not in l]; open(p, 'w').writelines(L)
# ==== p29: the steam plant doubled along the same belt
W.flush()
g = 'steam2'; B = 20
W.rm(14, 76, 14, 76)
W.belt(g, [(B, 76), (B, 93)])
for k in range(6, 12):
    y = 59 + 3 * k
    hand(g, B + 1, y, 'W'); W.add(g, 'boiler', B + 2, y, 'E'); W.add(g, 'steam-engine', B + 6, y, 'E'); W.add(g, 'steam-engine', B + 11, y, 'E')
    hand(g, B - 1, y, 'E'); W.add(g, 'boiler', B - 2, y, 'W'); W.add(g, 'steam-engine', B - 6, y, 'W'); W.add(g, 'steam-engine', B - 11, y, 'W')
W.autopole(g); W.connect(g); W.flush()
p = os.path.join(HERE, 'out', 'steam2.fkp'); L = [l for l in open(p) if 'oil2/' not in l]; open(p, 'w').writelines(L)
job('job_boilb', R4, 'E', 'boiler', 12); job('job_sengb', R4, 'S', 'steam-engine', 24)
g = 'pu2'
for x in (27, 34):
    W.add(g, A2, x, -43, 'N', recipe='processing-unit'); W.add(g, 'requester-chest', x - 3, -43, **reqs(electronic_circuit=120, advanced_circuit=20)); hand(g, x - 2, -43, 'W', 'fast-inserter')
    hand(g, x + 2, -43, 'W', **limit('processing-unit', 1000)); W.add(g, 'passive-provider-chest', x + 3, -43)
W.autopole(g); W.flush()
p = os.path.join(HERE, 'out', 'pu2.fkp'); L = [l for l in open(p) if 'oil2/' not in l]; open(p, 'w').writelines(L)
job('job_speed', R4, 'W', 'speed-module', 12, mach=A2); job('job_givec', R4, 'E', 'passive-provider-chest', 30)
W.flush()
# ==== p30: the eastern iron (2.0M at 275..306,-67..-40): four ports in a chain build it, one belt of ore west, twenty electric furnaces that give to the robots
W.flush()
g3 = __import__('fk.terrain', fromlist=['load']).load(os.path.join(HERE, 'ground3.txt')); W.block |= {tuple(c) for c in g3.blocking()} | {tuple(c) for c in g3.cliffs}
IY = -46; g = 'iron2p'
for x, y in ((110, -37), (159, -39), (208, -39), (257, -39)): W.add(g, 'roboport', x, y)
for x, y in ((106, -36), (133, -38), (155, -38), (182, -38), (204, -38), (231, -38), (253, -38), (270, -38)): W.add(g, 'big-electric-pole', x, y)
W.add(g, 'big-electric-pole', 100, -22 - 6)
W.autopole(g); W.connect(g)
g = 'iron2'
W.belt(g, [(305, IY), (92, IY)])
for k in range(10):
    x = 277 + 3 * k
    W.add(g, 'electric-mining-drill', x, IY - 2, 'S'); W.add(g, 'electric-mining-drill', x, IY + 2, 'N')
    x = 93 + 3 * k
    for s_, a in ((-1, 'S'), (1, 'N')):
        hand(g, x, IY + s_, a); W.add(g, 'electric-furnace', x, IY + 3 * s_); hand(g, x, IY + 5 * s_, a, **limit('iron-plate', 12000)); W.add(g, 'passive-provider-chest', x, IY + 6 * s_)
W.autopole(g); W.connect(g); W.flush()
for n_ in ('iron2p', 'iron2'):
    p = os.path.join(HERE, 'out', n_ + '.fkp'); L = [l for l in open(p) if 'oil2/' not in l or n_ == 'iron2p']; open(p, 'w').writelines(L)
print({k: __import__('collections').Counter(W.ents[e]['name'] for e in W.groups[k]) for k in ('iron2p', 'iron2')})
job('job_porte', R4, 'S', 'roboport', 4); job('job_efurn3', R4, 'E', 'electric-furnace', 20, mach=A2); job('job_pole2', R4, 'W', 'medium-electric-pole', 60)
W.flush()
job('job_pipe', R4, 'S', 'pipe', 160)
W.variants['store2'] = ['fkp 3 store2'] + [f'e pt{i} storage-chest {x},{y}' for i, (x, y) in enumerate(((53, -73), (53, -72), (53, -71), (54, -73), (54, -72), (54, -71)))]
W.variants['westchest'] = ['fkp 3 westchest', 'e wc storage-chest 27,-4']
W.flush()
