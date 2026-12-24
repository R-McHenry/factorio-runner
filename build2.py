# ---- smelting: ore on the left lane, coal on the right, furnaces both sides, plates away north
def smelter(g, X, Y, cells, plate, side='WE', mach='stone-furnace'):
    """trunk column X, its first cell at Y (fed from both sides), going north; `cells` = which cells of 8 furnaces"""
    for k in cells:
        y0 = Y - 5 - 9 * k
        for y in range(Y - 9 * k - (0 if k == 0 else 1) + (0 if k else 0), Y - 9 * k - 10, -1):
            if W.at(X, y) is None and y >= Y - 9 * k - 9 + (0): W.add(g, 'transport-belt', X, y, 'N')
        W.add(g, 'medium-electric-pole', X - 2, y0); W.add(g, 'medium-electric-pole', X + 3, y0)
        for dy, fy in ((3, 4), (1, 2), (-1, -1), (-3, -3)):
            for sd in side:
                s_ = -1 if sd == 'W' else 1
                W.add(g, 'inserter', X + s_, y0 + dy, 'E' if sd == 'W' else 'W')
                W.add(g, mach, X - 2 if sd == 'W' else X + 3, y0 + fy, recipe=plate) if 0 else W.add(g, mach, X - 2 if sd == 'W' else X + 3, y0 + fy)
                W.add(g, 'inserter', X + 4 * s_, y0 + dy, 'E' if sd == 'W' else 'W')
def smelt_out(g, X, Y, n, top):
    """the two plate belts and where they meet: (X, top) facing north, a lane each"""
    W.belt(g, [(X - 5, Y - 1), (X - 5, top), (X - 1, top)], 'E'); W.belt(g, [(X + 5, Y - 1), (X + 5, top), (X + 1, top)], 'W')
    W.add(g, 'transport-belt', X, top, 'N')
def mine_v(g, X, rows, belt_from, belt_to, ore, ys=None):
    for y in rows:
        for dx, d in ((-2, 'E'), (2, 'W')): W.add(g, 'electric-mining-drill', X + dx, y, d)
# iron: mine column x=-10, trunk x=-9
smelter('fe1', -9, 58, [0], 'iron-plate')
W.belt('fe_belt', [(-10, 82), (-10, 58)], 'E'); W.belt('fe_belt2', [(-10, 87), (-10, 83)])
smelt_out('fe_belt', -9, 58, 3, 30)
W.belt('fe_m1', [(-9, 29), (0, 29), (0, 33)])
hand('fe_m1', 1, 31, 'W', 'fast-inserter', **limit('iron-plate', 300)); W.add('fe_m1', 'passive-provider-chest', 2, 31)
W.belt('fe_main', [(0, 34), (0, 36), (32, 36)])
for x in (18,):
    hand('fe_main', x, 37, 'N', 'fast-inserter', **limit('iron-plate', 400)); W.add('fe_main', 'passive-provider-chest', x, 38)
# coal: mine row y=54
W.belt('co_belt', [(41, 54), (33, 54)]); W.belt('co_belt2', [(46, 54), (42, 54)])
for x in (36, 39):
    for y, d in ((52, 'S'), (56, 'N')): W.add('co1' if x == 36 else 'co2', 'electric-mining-drill', x, y, d)
COALSPLIT = (2, 60)
P('co_belt', (32, 54), 'W', (3, 60), 'W', avoid=[(x, y) for x in range(5, 13) for y in range(40, 50)])
W.add('co_belt', 'splitter', 2, 59, 'W')      # cells 2,59 and 2,60
P('co_belt', (1, 59), 'W', (-8, 58), 'W', avoid=[(1, 60), (0, 60)])
W.autopole('co1'); W.autopole('co2')
for y in (67, 70, 73): 
    for dx, d in ((-2, 'E'), (2, 'W')): W.add('fe_mine1', 'electric-mining-drill', -10 + dx, y, d)
for y in (76, 78, 80, 82): W.add('burners', 'burner-mining-drill', -12, y, 'E'); W.add('burners', 'burner-mining-drill', -8, y - 1, 'W')
W.autopole('fe_m1'); W.autopole('fe1'); W.autopole('fe_mine1'); W.autopole('fe_main')
# ---- mall, second chest: belts, inserters, green packs
g = 'mall_b'
frame(g, R3, iron_plate=20, iron_gear_wheel=20, electronic_circuit=10, transport_belt=10, inserter=10)
for n in ('transport-belt', 'inserter', 'logistic-science-pack'):
    R, d, st = SITES[n]; site(g, *R, d, n, st, build=False, out='passive-provider-chest')
W.autopole(g)
mk('m_belt', *R3, 'N', 'transport-belt'); mk('m_ins', *R3, 'E', 'inserter'); mk('m_green', *R3, 'S', 'logistic-science-pack')
for q_ in [k for k in W.groups if k.startswith('m_')]: W.autopole(q_)
# ---- copper: mine row y=32, trunk x=-24
def mine_h(g, y, xs):
    for x in xs:
        W.add(g, 'electric-mining-drill', x, y - 2, 'S'); W.add(g, 'electric-mining-drill', x, y + 2, 'N')
W.belt('cu_belt2', [(-57, 32), (-46, 32)]); W.belt('cu_belt', [(-45, 32), (-35, 32), (-35, 58), (-25, 58)])
smelter('cu1', -24, 58, [0], 'copper-plate')
smelt_out('cu_belt', -24, 58, 3, 30)
W.belt('cu_main', [(-24, 29), (-24, 26), (32, 26)])
for x in (18, 24):
    hand('cu_main', x, 25, 'S', 'fast-inserter', **limit('copper-plate', 400)); W.add('cu_main', 'passive-provider-chest', x, 24)
P('co_cu', (1, 60), 'W', (-23, 58), 'W', avoid=[(x, 59) for x in range(-22, 2)])
mine_h('cu_mine1', 32, (-38, -41, -44))
for q_ in ('cu1', 'cu_mine1', 'cu_main'): W.autopole(q_)
# ---- stone: drills into a chest
for x, d in ((62, 'E'), (66, 'W')): W.add('stone', 'electric-mining-drill', x, -9, d)
W.add('stone', 'passive-provider-chest', 64, -9); W.autopole('stone')
# ---- more labs, hand to hand from the first
def labarm(g, dx, dy, ks):
    f = {(1, 0): 'W', (-1, 0): 'E', (0, 1): 'N', (0, -1): 'S'}[(dx, dy)]
    for k in ks:
        hand(g, LR[0] + dx * (1 + 4 * k), LR[1] + dy * (1 + 4 * k), f); W.add(g, 'lab', LR[0] + dx * (3 + 4 * k), LR[1] + dy * (3 + 4 * k))
labarm('labs2', -1, 0, [1, 2]); labarm('labs2', 1, 0, [0, 1]); labarm('labs2', 0, -1, [0, 1]); labarm('labs2', 0, 1, [0])
W.autopole('labs2')
# ---- science: two more of red and green each
S1 = (39, 14)
def sci(g='sci1', m='assembling-machine-1'):
    frame(g, S1, iron_gear_wheel=30, copper_plate=30, inserter=20, transport_belt=20)
    for d, n in (('N', 'logistic-science-pack'), ('E', 'automation-science-pack'), ('S', 'logistic-science-pack'), ('W', 'automation-science-pack')): site(g, *S1, d, n, 40, mach=m)
    W.autopole(g)
sci()
# ==== p03: growth
W.flush()
MORE = {'stone-furnace': 20, 'copper-cable': 60, 'electronic-circuit': 100, 'iron-gear-wheel': 100, 'lab': 3, 'automation-science-pack': 40, 'electric-mining-drill': 14, 'assembling-machine-1': 12}
def more(e):
    c = e['a'].get('logistic_condition')
    if c: return limit(c['first_signal']['name'], MORE.get(c['first_signal']['name'], c['constant']))
W.variant('mall_a', 'mall_a2', more)
W.add('port4', 'roboport', -39, 51); W.autopole('port4')
W.rm(-13, 74, -7, 82) if False else None
for k in list(W.groups['burners']): W.rmkey(k)
for y in (76, 79, 82, 85):
    for dx, d in ((-2, 'E'), (2, 'W')): W.add('fe_mine2', 'electric-mining-drill', -10 + dx, y, d)
W.autopole('fe_mine2')
mine_h('cu_mine2', 32, (-47, -50, -53, -56)); W.autopole('cu_mine2')
smelter('fe2', -9, 58, [1], 'iron-plate'); smelter('fe3', -9, 58, [2], 'iron-plate')
smelter('cu2', -24, 58, [1], 'copper-plate'); smelter('cu3', -24, 58, [2], 'copper-plate')
W.rm(-9, 31, -9, 31); W.rm(-24, 31, -24, 31)      # the ore ends at the last hand, not in the plates
for q_ in ('fe2', 'fe3', 'cu2', 'cu3'): W.autopole(q_)
# circuits: copper main y=26 above, iron main y=36 below
def circ_unit(g, x, mach='assembling-machine-1'):
    hand(g, x, 27, 'N', 'fast-inserter'); W.add(g, mach, x, 29, recipe='copper-cable')
    hand(g, x - 1, 31, 'N', 'fast-inserter'); hand(g, x + 1, 31, 'N', 'fast-inserter')
    W.add(g, mach, x, 33, recipe='electronic-circuit'); hand(g, x, 35, 'S')
    if x % 12 == 2: hand(g, x + 2, 33, 'W', **limit('electronic-circuit', 1000)); W.add(g, 'passive-provider-chest', x + 3, 33)
    else: hand(g, x - 2, 33, 'E', **limit('electronic-circuit', 1000))
for i, x in enumerate((14, 20, 26, 32)):
    for c in [c for c, v in W.reserve.items() if v == 'circuits' and x - 2 <= c[0] <= x + 3 and 27 <= c[1] <= 35]: W.reserve.pop(c)
    circ_unit(f'circ{i+1}', x); W.autopole(f'circ{i+1}')
# gears and pipes straight off the iron main
def offbelt(g, x, recipe, n, mach='assembling-machine-1', chest='passive-provider-chest'):
    hand(g, x, 37, 'N', 'fast-inserter' if recipe == 'iron-gear-wheel' else 'inserter'); W.add(g, mach, x, 39, recipe=recipe)
    hand(g, x, 41, 'N', **limit(recipe, n)); W.add(g, chest, x, 42)
offbelt('gearbelt', 14, 'iron-gear-wheel', 300, chest='storage-chest'); offbelt('pipebelt', 28, 'pipe', 200, chest='storage-chest')
W.autopole('gearbelt'); W.autopole('pipebelt')
# ---- the job shop: one chest, four sides, each side gets one product after another
def job(g, R, d, recipe, n, mach='assembling-machine-1', product=None, inn='inserter'):
    """a side of an asking chest set to another product: hands and machine drawn, not kept in the world"""
    rx, ry = R; dx, dy = D[d]; f = OPP[d]; L = [f'fkp 3 {g}']
    for nm, k, a in ((inn, 1, ing(recipe)), (mach, 3, dict(recipe=recipe)), ('inserter', 5, limit(product or recipe, n))):
        L.append(f"e j{k} {nm} {rx+k*dx},{ry+k*dy}" + (f' {f}' if k != 3 and f != 'N' else '') + ''.join(f' {a_}={q(v)}' for a_, v in a.items()))
    W.variants[g] = L
def jobbox(R, d):
    x0, x1 = sorted((R[0] + D[d][0], R[0] + 5 * D[d][0])); y0, y1 = sorted((R[1] + D[d][1], R[1] + 5 * D[d][1]))
    return f'{x0 - (1 if x0 == x1 else 0)},{y0 - (1 if y0 == y1 else 0)},{x1 + (1 if x0 == x1 else 0)},{y1 + (1 if y0 == y1 else 0)}'
R4 = (33, -4)
frame('shop', R4, iron_plate=40, iron_gear_wheel=40, electronic_circuit=40, pipe=20, steel_plate=40, stone_brick=20, stone=20, transport_belt=20, copper_plate=20, inserter=10, assembling_machine_1=4)
for d in 'WSE':
    site('shop', *R4, d, 'pipe', 1, build=False, out='passive-provider-chest')
W.autopole('shop')
hs = [k for k in W.groups['shop'] if 'inserter' in W.ents[k]['name']]      # the jobs bring their own hands
for k in hs: W.groups['shop'].remove(k); W.ents[k]['g'] = 'jobs'
W.groups['jobs'] = hs; W.done.add('jobs')
for k in list(W.groups['kiln']):
    if 'pole' not in W.ents[k]['name']: pass

JOBS = {'job_fast': ('W', 'fast-inserter', 40), 'job_tank': ('E', 'storage-tank', 3), 'job_steelfurnace': ('E', 'steel-furnace', 24), 'job_long': ('W', 'long-handed-inserter', 20), 'job_under': ('S', 'underground-belt', 20), 'job_split': ('E', 'splitter', 10),
 'job_asm2': ('W', 'assembling-machine-2', 10), 'job_ptg': ('S', 'pipe-to-ground', 30), 'job_chest': ('E', 'steel-chest', 10),
 'job_chem': ('W', 'chemical-plant', 5), 'job_refinery': ('S', 'oil-refinery', 2), 'job_jack': ('E', 'pumpjack', 3)}
for n, (d, r, k) in JOBS.items(): job(n, R4, d, r, k)
job('job_stick', R1, 'W', 'iron-stick', 100); job('job_pole', R1, 'S', 'medium-electric-pole', 60)
def clear3(R, d):
    """plan lines that order out the two hands and the machine of one side"""
    rx, ry = R; dx, dy = D[d]
    return [f'decon {rx+k*dx},{ry+k*dy},{rx+k*dx},{ry+k*dy}' if k != 3 else f'decon {rx+3*dx-1},{ry+3*dy-1},{rx+3*dx+1},{ry+3*dy+1}' for k in (1, 3, 5)]
def swap(R, d, new): return clear3(R, d) + [f'paste out/{new}.fkp @0,0 ghosts']
W.flush()
# steel: plates off the iron main, coal off the coal belt

def steel(X=19, Y=53):
    g = 'steel'
    smelter(g, X, Y, [0], 'steel-plate'); W.rm(X, Y - 9, X, Y - 9)
    W.belt(g, [(X - 5, Y - 1), (X - 5, Y - 10), (X - 1, Y - 10)], 'E'); W.belt(g, [(X + 5, Y - 1), (X + 5, Y - 10), (X + 1, Y - 10)], 'W')
    W.belt(g, [(X, Y - 10), (X, Y - 12)]); hand(g, X + 1, Y - 11, 'W', 'fast-inserter', **limit('steel-plate', 600)); W.add(g, 'passive-provider-chest', X + 2, Y - 11)
    # plates and coal: splitters in the standing belts
    W.rm(0, 34, 0, 34); W.add('steel_s', 'splitter', 0, 34, 'S')      # cells 0 and 1
    P('steel_s', (1, 35), 'S', (X - 1, Y), 'E')
    W.rm(27, 54, 27, 54); W.add('steel_s', 'splitter', 27, 53, 'W')
    W.belt('steel_s', [(26, 53), (X + 1, 53)])
    W.autopole(g)
steel()
W.flush()
# ==== p04: a coal line north, bricks, oil
for k in [k for k in W.groups['kiln'] if 'pole' not in W.ents[k]['name']]: W.rmkey(k)
for c in [c for c, v in W.reserve.items() if v == 'mains' and c[0] > 40]: W.reserve.pop(c)
g = 'coal_n'
W.belt(g, [(53, 62), (53, 43)])
for y in (61, 58, 55, 52): 
    for dx, d in ((-2, 'E'), (2, 'W')): W.add('co3', 'electric-mining-drill', 53 + dx, y, d)
P(g, (53, 42), 'N', (54, -7), 'N'); W.belt(g, [(54, -8), (54, -17)])
W.autopole('co3')
g = 'brick'
for dy, oy, od, y in ((-15, -14, 'N', -15), (-10, -12, 'S', -10)):
    W.add(g, 'electric-mining-drill', 59, y, 'W'); W.add(g, 'stone-furnace', 57, y); hand(g, 55, y, 'W'); hand(g, 56, oy, od, **limit('stone-brick', 1000))
W.add(g, 'storage-chest', 56, -13); W.autopole(g)
W.add('port5', 'roboport', 29, -21); W.autopole('port5')
# crude, refineries, the four pipes over them
for x in range(-6, 48):
    for y in (-34, -32, -30, -28, -20, -18): W.reserve[(x, y)] = 'pipes'
for x in (0, 2, 4, 10, 12, 14):
    for y in (-27, -29, -31): W.reserve[(x, y)] = 'pipes'
for x in (1, 11):
    for y in (-21, -19): W.reserve[(x, y)] = 'pipes'
g = 'crude'
for x in (6, 11, 16): 
    for a in range(-1, 2):
        for b in range(-1, 2): W.reserve.pop((x + a, -10 + b), None)
    W.add(g, 'pumpjack', x, -10); W.add(g, 'pipe', x + 1, -12)
def pipes(g, x0, y0, x1, y1):
    for x in range(min(x0, x1), max(x0, x1) + 1):
        for y in range(min(y0, y1), max(y0, y1) + 1):
            if W.at(x, y) is None: W.add(g, 'pipe', x, y)
def dive(g, x, y0, y1):
    """a pipe-to-ground pair up or down a column: open ends at y0 and y1, looking outward"""
    lo, hi = min(y0, y1), max(y0, y1); W.add(g, 'pipe-to-ground', x, lo, 'N'); W.add(g, 'pipe-to-ground', x, hi, 'S')
pipes(g, 7, -13, 17, -13); dive(g, 12, -14, -19)
RX = (2, 12)
pipes(g, RX[0] + 1, -20, RX[-1] + 11, -20)
BUS = dict(gas=-28, heavy=-30, light=-32, water=-34)
for x in RX: W.add(g, 'oil-refinery', x, -24, recipe='basic-oil-processing'); W.add(g, 'pipe', x + 1, -21); W.add(g, 'pipe', x + 2, -27)
pipes('gas', 4, -28, 34, -28)
# water
W.add('water', 'offshore-pump', -11, -49, 'W')
P('water', (-10, -49), 'E', (-5, -34), 'S', kind='pipe')
pipes('water', -5, -34, 34, -34)
def plant2(g, x, recipe, ins, out=None, mach='chemical-plant', **a):
    """a chemical plant at x over the pipes, fluids from below: ins = [(side, bus)], out = (side, bus)"""
    W.add(g, mach, x, -38, 'S', recipe=recipe, **a)
    for sx, b in ins:
        if b == 'water': pipes(g, x + sx, -36, x + sx, -35)
        else: dive(g, x + sx, -36, BUS[b] - 1)
    if out: W.add(g, 'pipe', x + 1, -40); W.add(g, 'pipe', x + 2, -40); dive(g, x + 2, -39, BUS[out] - 1)
plant2('sulfur', 17, 'sulfur', [(1, 'water'), (-1, 'gas')])
hand('sulfur', 17, -40, 'S', **limit('sulfur', 300)); W.add('sulfur', 'storage-chest', 17, -41)
plant2('plastic', 27, 'plastic-bar', [(-1, 'gas')])
hand('plastic', 27, -40, 'N'); hand('plastic', 29, -38, 'W', **limit('plastic-bar', 600)); W.add('plastic', 'storage-chest', 30, -38)
for x in (2, 7, 12, 21, 32):       # room kept for the crackers, the acid and the lubricant
    for a in range(-1, 3):
        for b in range(-41, -34): W.reserve[(x + a, b)] = 'chem'
P('coal_n', (54, -18), 'N', (34, -41), 'W', avoid=[(x, y) for x in range(-5, 44) for y in range(-36, -26)]); W.belt('coal_n', [(33, -41), (26, -41)])
for q_ in ('crude', 'sulfur', 'plastic'): W.autopole(q_)
# red circuits and blue packs
RC, B1 = (45, 20), (45, 8)
g = 'redc'
frame(g, RC, copper_cable=120, electronic_circuit=60, plastic_bar=60)
for d in 'WNES': site(g, *RC, d, 'advanced-circuit', 300, mach='assembling-machine-2', inn='fast-inserter', out='active-provider-chest' if d == 'E' else 'passive-provider-chest')
g = 'blue1'
frame(g, B1, sulfur=20, advanced_circuit=60, engine_unit=30, steel_plate=30, iron_gear_wheel=30, pipe=40)
for d, r in (('W', 'engine-unit'), ('N', 'chemical-science-pack'), ('S', 'chemical-science-pack'), ('E', 'engine-unit')): site(g, *B1, d, r, 60, mach='assembling-machine-2')
W.autopole('redc'); W.autopole('blue1')


import re
RG = '''logistic-science-pack fast-inserter steel-processing automation-2 logistics electric-energy-distribution-1 fluid-handling engine oil-gathering
 oil-processing plastics advanced-circuit sulfur-processing chemical-science-pack'''.split()
RGB = '''flammables battery advanced-oil-processing lubricant electric-engine robotics construction-robotics logistic-robotics processing-unit advanced-material-processing concrete rocket-fuel low-density-structure solar-energy advanced-material-processing-2 research-speed-1
 rocket-silo research-speed-2 worker-robots-speed-1 worker-robots-speed-2 worker-robots-storage-1 research-speed-3 mining-productivity-2 inserter-capacity-bonus-2 uranium-mining research-speed-2 mining-productivity-1 modules logistics-2 productivity-module speed-module efficiency-module electric-energy-accumulators solar-energy landfill bulk-inserter inserter-capacity-bonus-1'''.split()
KEEP = ('on keep repeat 30s when alert no-research do research ' + ' '.join(RG) + '\non keepb repeat 30s when alert no-research and research chemical-science-pack do research ' + ' '.join(RGB))
TECHS = []
def expand(text):
    """plan shorthand: `swap R1 W job` = order out that side's hands and machine and paste the new one"""
    out = []
    text = text.replace('KEEP', KEEP)
    for l in text.split('\n'):
        m = re.match(r'([\s(\[]*)swap (\w+) (\w) (\w+)', l)
        if m: out += [(m[1] if i == 0 else ' ' * len(m[1])) + z for i, z in enumerate(swap(globals()[m[2]], m[3], m[4]))]
        else: out.append(l)
    return '\n'.join(out)
exec(open(os.path.join(HERE, "build3.py")).read())
exec(open(os.path.join(HERE, "build4.py")).read())
exec(open(os.path.join(HERE, "build5.py")).read())
exec(open(os.path.join(HERE, "build6.py")).read())
exec(open(os.path.join(HERE, "build7.py")).read())
exec(open(os.path.join(HERE, "build8.py")).read())
exec(open(os.path.join(HERE, "build9.py")).read())
import glob
for f in glob.glob(os.path.join(HERE, 'plans', '*.plan')): open(os.path.join(HERE, os.path.basename(f)), 'w').write(expand(open(f).read()))

exec(open(os.path.join(HERE, "build10.py")).read())
