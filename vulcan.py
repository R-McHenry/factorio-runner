"""Vulcanus: the calcite post, the works at the tungsten field. python challenge/vulcan.py writes out/v_*.fkp"""
from lib import *
import sys
from collections import Counter
V = World('vulcanus.txt'); A2 = 'assembling-machine-2'
V.ore = {}      # nothing here is kept off ore
def hand(g, x, y, d, name='inserter', **a): return V.add(g, name, x, y, d, **a)
def ing(r): return filt(*[i['name'] for i in CAT.recipe(r)['ingredients'] if i['type'] == 'item'][:5])
def ask(g, x, y, **r): V.add(g, 'requester-chest', x, y, **reqs(**r))
def give(g, x, y): V.add(g, 'passive-provider-chest', x, y)
# ---- calcite post: four drills into two chests; the spider's robots take a full chest down and carry what it holds
W0 = V; V = World('vulcanus.txt'); V.ore = {}; g = 'v_calcite'; KX, KY = 152, 84
V.add(g, 'medium-electric-pole', KX, KY - 2)
for dx in (0, 7):
    V.add(g, 'steel-chest', KX + dx, KY); V.add(g, 'electric-mining-drill', KX + dx - 2, KY, 'E'); V.add(g, 'electric-mining-drill', KX + dx + 2, KY, 'W')
for i in range(6): V.add(g, 'solar-panel', KX - 5 + 3 * i, KY - 4 - (3 if False else 0))
V.autopole(g); V.write(g); print(g, dict(Counter(V.ents[e]['name'] for e in V.groups[g])), V.unpowered(g)); V = W0
# ---- the works
V.poles_first = True
g = 'v_base'; V.add(g, 'medium-electric-pole', -80, -240)
V.add(g, 'roboport', -84, -244); V.add(g, 'roboport', -60, -246); V.add(g, 'cargo-landing-pad', -96, -246)
for x in (-79, -78, -77, -76): V.add(g, 'storage-chest', x, -243)
V.add(g, 'requester-chest', -81, -244, **reqs(construction_robot=20)); hand(g, -82, -244, 'E')      # robots into the port: a spider's robots do not carry their own kind
g = 'v_lava'
V.add(g, 'offshore-pump', -60, -222, 'E')      # one of the few spots by this lake the game takes a pump at
for x in range(-79, -64): V.add(g, 'pipe', x, -226)
for x in range(-65, -60): V.add(g, 'pipe', x, -222)
V.add(g, 'pipe-to-ground', -65, -223, 'S'); V.add(g, 'pipe-to-ground', -65, -225, 'N')      # under the stone belt
FE, CU, FW, FP = (-70, -229), (-78, -229), (-70, -236), (-78, -236)
def found(g, c, r): V.add(g, 'foundry', *c, recipe=r)
found('v_f1', FE, 'molten-iron-from-lava'); found('v_f2', FW, 'tungsten-plate'); found('v_f3', CU, 'molten-copper-from-lava'); found('v_f4', FP, 'metallurgic-science-pack')
g = 'v_melt'
for x, y in ((-71, -232), (-71, -233), (-77, -232), (-77, -233), (-69, -232), (-69, -233), (-68, -233), (-67, -233)): V.add(g, 'pipe', x, y)
ask(g, -74, -230, calcite=100); hand(g, -73, -230, 'W'); hand(g, -75, -230, 'E')
hand(g, -73, -228, 'E', **filt('stone')); hand(g, -75, -228, 'W', **filt('stone'))
V.belt(g, [(-74, -228), (-74, -228)], last='S') if False else V.add(g, 'transport-belt', -74, -228, 'S')
V.add(g, 'underground-belt', -74, -227, 'S', ug='in'); V.add(g, 'underground-belt', -74, -225, 'S', ug='out')
V.belt(g, [(-74, -224), (-64, -224)]); hand(g, -63, -224, 'W')
g = 'v_pack'
ask(g, -74, -237, tungsten_ore=100); hand(g, -73, -237, 'W')
hand(g, -73, -235, 'E', **limit('tungsten-plate', 200)); give(g, -74, -235); hand(g, -75, -235, 'E')
ask(g, -82, -236, tungsten_carbide=60); hand(g, -81, -236, 'W', 'fast-inserter'); hand(g, -81, -238, 'E'); give(g, -82, -238)
g = 'v_drillmaker'; V.add(g, 'foundry', -64, -234, 'E', recipe='big-mining-drill')      # a foundry's recipe: the second foundry
V.add(g, 'pipe', -67, -234); V.add(g, 'pipe', -67, -235)
ask(g, -64, -238, advanced_circuit=20, electric_engine_unit=20, tungsten_carbide=20, electric_mining_drill=1); hand(g, -64, -237, 'N', **ing('big-mining-drill'))
hand(g, -64, -231, 'N', **limit('big-mining-drill', 1)); give(g, -64, -230)
g = 'v_carbide'
def empt(x, y, what):
    V.add(g, A2, x, y, recipe=f'empty-{what}-barrel'); ask(g, x - 3, y, **{what + '-barrel': 10}); hand(g, x - 2, y, 'W'); hand(g, x + 2, y, 'W'); give(g, x + 3, y)
empt(-90, -237, 'sulfuric-acid')
for x, y in ((-90, -235), (-90, -234), *[(x, -234) for x in range(-89, -83)]): V.add(g, 'pipe', x, y)
V.add(g, A2, -90, -232, recipe='tungsten-carbide'); V.add(g, A2, -84, -232, recipe='tungsten-carbide')
ask(g, -87, -232, tungsten_ore=100, carbon=60); hand(g, -88, -232, 'E'); hand(g, -86, -232, 'W')
hand(g, -88, -231, 'W', **limit('tungsten-carbide', 300)); hand(g, -86, -231, 'E', **limit('tungsten-carbide', 300)); give(g, -87, -231)
g = 'v_foundrymaker'
empt(-100, -237, 'lubricant'); V.add(g, 'pipe', -100, -235); V.add(g, 'pipe', -100, -234); V.add(g, A2, -100, -232, recipe='foundry')
ask(g, -97, -232, steel_plate=50, electronic_circuit=30, tungsten_carbide=50, refined_concrete=20); hand(g, -98, -232, 'E', **ing('foundry'))
hand(g, -102, -232, 'E', **limit('foundry', 1)); give(g, -103, -232)
for i, (x, y) in enumerate(((-58, -239), (-58, -233), (-50, -239), (-50, -233), (-50, -227), (-58, -227 - 100))):
    if y < -300: continue
    g = f'v_drill{i+1}'; V.add(g, 'big-mining-drill', x, y, 'W'); give(g, x - 3, y)
for g in ('v_base', 'v_melt', 'v_pack', 'v_drillmaker', 'v_carbide', 'v_foundrymaker', 'v_f1', 'v_f2', 'v_f3', 'v_f4') + tuple(f'v_drill{i}' for i in range(1, 6)): V.autopole(g)
g = 'v_solar'; n = 0
for y in (-221, -218, -214, -211):
    for x in range(-100, -65, 3):
        if n < 44:
            try: V.add(g, 'solar-panel', x, y); n += 1
            except Clash: pass
V.autopole(g); print('panels', n)
# ---- the silo there: its maker, the silo, the chest of its parts; more panels
g = 'v_silomaker'; V.add(g, A2, -106, -254, recipe='rocket-silo'); ask(g, -102, -254, steel_plate=200, concrete=200, pipe=100, processing_unit=100, electric_engine_unit=100); hand(g, -104, -254, 'E', 'fast-inserter', **ing('rocket-silo'))
hand(g, -108, -254, 'E', **limit('rocket-silo', 1)); give(g, -109, -254); V.autopole(g)
g = 'v_silo'; V.add(g, 'rocket-silo', -88, -252, recipe='rocket-part', use_transitional_requests=True)
ask(g, -82, -252, processing_unit=60, low_density_structure=60, rocket_fuel=60); hand(g, -83, -252, 'E', 'fast-inserter'); V.autopole(g)
g = 'v_solar2'; n = 0
for y in (-207, -204, -201, -198, -195):
    for x in range(-118, -85, 3):
        if n < 42:
            try: V.add(g, 'solar-panel', x, y); n += 1
            except Clash: pass
V.autopole(g); print('panels2', n)
for k in V.groups:
    if k != 'kit': V.write(k); print(k, dict(Counter(V.ents[e]['name'] for e in V.groups[k])), V.unpowered(k) or '')
print('nets', [len(v) for v in V.nets().values()])
if len(sys.argv) > 1: V.draw(*map(int, sys.argv[1].split(',')))
# ---- the acid line: pumpjacks on three geysers in the south-east, undergrounds to the carbide makers
if os.environ.get('ACID'):
    g = 'v_acid'; V.poles_first = False
    for x, y in ((88, -38), (93, -44), (96, -49)): V.add(g, 'pumpjack', x, y, 'N')
    V.path(g, (97, -51), 'N', (94, -46), 'W', kind='pipe', pad=15); V.path(g, (94, -47) if V.at(94, -47) is None else (93, -46), 'W', (89, -40), 'S', kind='pipe', pad=15)
    V.path(g, (88, -40), 'W', (-83, -234), 'W', kind='pipe', pad=50, ugcost=2)
    def bury(V, g):
        """straight runs of plain pipe become pairs of pipe-to-ground"""
        cells = {(V.ents[e]['x'], V.ents[e]['y']) for e in V.groups[g] if V.ents[e]['name'] == 'pipe'}; ends = {(V.ents[e]['x'], V.ents[e]['y']) for e in V.groups[g] if V.ents[e]['name'] == 'pipe-to-ground'}
        near = lambda c: [d for d, (dx, dy) in D.items() if (c[0] + dx, c[1] + dy) in cells | ends or V.at(c[0] + dx, c[1] + dy) is not None]
        for dx, dy, a, b in ((1, 0, 'W', 'E'), (0, 1, 'N', 'S')):
            flat = {c for c in cells if set(near(c)) == {a, b}}
            for c in sorted(flat):
                if c not in flat or (c[0] - dx, c[1] - dy) in flat: continue
                run = [c]
                while (run[-1][0] + dx, run[-1][1] + dy) in flat: run.append((run[-1][0] + dx, run[-1][1] + dy))
                while len(run) >= 4:
                    k = run[:11]; run = run[11:]
                    V.rm(k[0][0], k[0][1], k[-1][0], k[-1][1]); V.add(g, 'pipe-to-ground', *k[0], a); V.add(g, 'pipe-to-ground', *k[-1], b)
                    for q in k: cells.discard(q); flat.discard(q)
                    ends |= {k[0], k[-1]}
    bury(V, g)
    for x, y in ((100, -44), (100, -41), (96, -41)): V.add(g, 'solar-panel', x, y)
    for q in ((91, -41), (98, -43), (98, -47)): V.add(g, 'medium-electric-pole', *q)
    V.write(g); c = Counter(V.ents[e]['name'] for e in V.groups[g]); print(g, dict(c)); print([(V.ents[e]['x'], V.ents[e]['y']) for e in V.groups[g] if V.ents[e]['name'] == 'pipe'][::6])
