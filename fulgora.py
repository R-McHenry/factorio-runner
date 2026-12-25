"""Fulgora: the works on the vault island. python challenge/fulgora.py writes out/f_*.fkp"""
from lib import *
import sys, lib; lib.POWERED = lib.POWERED + ('lightning-rod',)
from collections import Counter
F = World('fulgora.txt'); A2 = 'assembling-machine-2'; ORE = dict(F.ore); F.ore = {}
OX, OY = -55, -104
def hand(g, x, y, d, name='inserter', **a): return F.add(g, name, x, y, d, **a)
def ing(r): return filt(*[i['name'] for i in CAT.recipe(r)['ingredients'] if i['type'] == 'item'][:5])
def ask(g, x, y, **r): F.add(g, 'requester-chest', x, y, **reqs(**r))
def give(g, x, y): F.add(g, 'passive-provider-chest', x, y)
def pipe(g, *cs):
    for a, b in zip(cs, cs[1:]):
        (x0, y0), (x1, y1) = a, b
        for x in range(min(x0, x1), max(x0, x1) + 1):
            for y in range(min(y0, y1), max(y0, y1) + 1):
                if F.at(OX + x, OY + y) is None: F.add(g, 'pipe', OX + x, OY + y)
def ug(g, x0, y0, x1, y1, a, b): F.add(g, 'pipe-to-ground', OX + x0, OY + y0, a); F.add(g, 'pipe-to-ground', OX + x1, OY + y1, b)
F.poles_first = True
# ---- ports, pad, stores
g = 'f_mall'; F.add(g, 'medium-electric-pole', -26, -120)
g = 'f_base'
F.add(g, 'roboport', -46, -112); F.add(g, 'roboport', -46, -88); F.add('f_pad', 'cargo-landing-pad', -36, -104)
for k in range(5): F.add(g, 'storage-chest', -51 + k, -83); F.add(g, 'storage-chest', -51 + k, -82)
ask(g, -43, -112, construction_robot=20); hand(g, -44, -112, 'E')
# ---- the maker's corner: rods, recyclers, accumulators, EM plants round one chest
g = 'f_mall'; MX, MY = -28, -118
ask(g, MX, MY, steel_plate=100, iron_gear_wheel=80, processing_unit=60, concrete=40, refined_concrete=60, copper_cable=60, stone_brick=20, holmium_plate=160, battery=20, iron_plate=20)
for d, r, n in (('W', 'lightning-rod', 24), ('E', 'accumulator', 100), ('S', 'recycler', 2)):
    dx, dy = D[d]; hand(g, MX + dx, MY + dy, OPP[d], **ing(r)); F.add(g, A2, MX + 3 * dx, MY + 3 * dy, recipe=r)
    hand(g, MX + 5 * dx, MY + 5 * dy, OPP[d], **limit(r, n)); give(g, MX + 6 * dx, MY + 6 * dy)
g = 'f_boot'; n = 0      # the first power: panels beside the maker, before any port draws on them
for y in (-127, -130):
    for x in range(-49, -28, 3): F.add(g, 'solar-panel', x, y); n += 1
print('first panels', n)
g = 'f_polemaker'; ask(g, -31, -106, steel_plate=50, copper_cable=50, iron_stick=100); hand(g, -30, -106, 'W'); F.add(g, A2, -28, -106, recipe='medium-electric-pole')
hand(g, -26, -106, 'W', **limit('medium-electric-pole', 50)); give(g, -25, -106)
g = 'f_empmaker'; hand(g, MX, MY - 1, 'S', **ing('electromagnetic-plant')); F.add(g, A2, MX, MY - 3, recipe='electromagnetic-plant'); hand(g, MX, MY - 5, 'S', **limit('electromagnetic-plant', 1)); give(g, MX, MY - 6)
# ---- recyclers: robots bring scrap, what comes out goes to the stores
def rec(i, x, y): g = f'f_rec{i}'; F.add(g, 'recycler', x, y, 'N'); ask(g, x - 1, y + 3, scrap=300); hand(g, x - 1, y + 2, 'S', 'fast-inserter'); F.add(g, 'active-provider-chest', x - 1, y - 3); return g
RECS = [rec(i + 1, -47 + 3 * i, -120) for i in range(5)]
def rec2(g, x, y, **rq): F.add(g, 'recycler', x, y, 'N'); ask(g, x - 1, y + 3, **rq); hand(g, x - 1, y + 2, 'S', 'fast-inserter'); F.add(g, 'active-provider-chest', x - 1, y - 3)      # the same, for another thing than scrap
rec2('f_rplas', -36, -95, processing_unit=100, iron_plate=100)
rec2('f_rgear', -32, -96, iron_gear_wheel=300, concrete=200)
# ---- the fluids: heavy oil at the row OY, solution down x+2, electrolyte down x-3, water down x-9
g = 'f_sol'
F.add(g, 'chemical-plant', OX + 3, OY - 14, 'N', recipe='ice-melting'); ask(g, OX + 6, OY - 14, ice=50); hand(g, OX + 5, OY - 14, 'E')
F.add(g, 'chemical-plant', OX + 3, OY - 6, 'N', recipe='holmium-solution'); ask(g, OX + 6, OY - 6, holmium_ore=50, stone=30); hand(g, OX + 5, OY - 6, 'E')
pipe(g, (2, -12), (2, -8)); pipe(g, (2, -4), (2, 7)); pipe(g, (2, 1), (7, 1))
F.add(g, A2, OX + 7, OY + 3, recipe='holmium-plate'); hand(g, OX + 9, OY + 3, 'W', **limit('holmium-plate', 600)); give(g, OX + 10, OY + 3)
g = 'f_oil'
PX = max(x for x in range(-90, -60) if all((q, OY) in F.block for q in range(-90, x + 1)))      # the last cell of oil on the row
F.add(g, 'offshore-pump', PX + 1, OY, 'W')
pipe(g, (PX + 2 - OX, 0), (-12, 0)); ug(g, -11, 0, -8, 0, 'W', 'E'); pipe(g, (-7, 0), (-3, 0)); pipe(g, (-7, 0), (-7, 18))
pipe(g, (2, -10), (-9, -10), (-9, 18))
F.add(g, 'chemical-plant', OX - 8, OY + 20, 'N', recipe='heavy-oil-cracking'); pipe(g, (-9, 22), (-9, 24), (-3, 24))
g = 'f_el'; EL = F.add(g, 'electromagnetic-plant', OX, OY, recipe='electrolyte'); hand(g, OX, OY - 3, 'N'); ask(g, OX, OY - 4, stone=30)
pipe(g, (0, 2), (0, 3), (-3, 3), (-3, 16))
def two(g, cy, r, n, **rq):
    F.add(g, 'electromagnetic-plant', OX, OY + cy, recipe=r); ask(g, OX - 1, OY + cy + 3, **rq); hand(g, OX - 1, OY + cy + 2, 'S', 'fast-inserter', **ing(r)); hand(g, OX + 1, OY + cy + 2, 'N', 'fast-inserter', **limit(r, n)); give(g, OX + 1, OY + cy + 3)
two('f_pk', 8, 'electromagnetic-science-pack', 3000, supercapacitor=20, accumulator=20)
two('f_sp', 16, 'supercapacitor', 100, battery=20, electronic_circuit=80, holmium_plate=40, superconductor=40)
two('f_sc', 24, 'superconductor', 200, copper_plate=40, plastic_bar=40, holmium_plate=40)
# ---- the silo and its maker
g = 'f_silo'; F.add(g, 'rocket-silo', -69, -92, recipe='rocket-part', use_transitional_requests=True); ask(g, -67, -86, processing_unit=60, low_density_structure=60, rocket_fuel=60); hand(g, -67, -87, 'S', 'fast-inserter')
g = 'f_mall2'; MX, MY = -36, -112      # boilers and steam engines out of scrap
ask(g, MX, MY, stone=40, iron_gear_wheel=60, iron_plate=60, pipe=80, stone_furnace=6)
for d, r, n in (('W', 'steam-engine', 6), ('E', 'boiler', 4)):
    dx, dy = D[d]; hand(g, MX + dx, MY + dy, OPP[d], **ing(r)); F.add(g, A2, MX + 3 * dx, MY + 3 * dy, recipe=r); hand(g, MX + 5 * dx, MY + 5 * dy, OPP[d], **limit(r, n)); give(g, MX + 6 * dx, MY + 6 * dy)
ask(g, -32, -101, stone=50); hand(g, -31, -101, 'W'); F.add(g, A2, -29, -101, recipe='stone-furnace'); hand(g, -27, -101, 'W', **limit('stone-furnace', 10)); give(g, -26, -101)
g = 'f_steam'      # the scrap's solid fuel burnt, on its ice
F.add(g, 'chemical-plant', -51, -80, 'N', recipe='ice-melting'); ask(g, -48, -80, ice=100); hand(g, -49, -80, 'E'); F.add(g, 'pipe', -52, -78)
for y in (-76, -73):
    ask(g, -54, y, solid_fuel=50); hand(g, -53, y, 'W'); F.add(g, 'boiler', -52, y, 'E'); F.add(g, 'steam-engine', -48, y, 'E'); F.add(g, 'steam-engine', -43, y, 'E')
g = 'f_rf'      # rocket fuel for the silo
F.add(g, A2, -60, -77, 'N', recipe='rocket-fuel'); F.add(g, 'pipe', -60, -79); ask(g, -57, -77, solid_fuel=100); hand(g, -58, -77, 'E'); hand(g, -58, -76, 'W', **limit('rocket-fuel', 300)); give(g, -57, -76)
F.add(g, A2, -60, -82, 'S', recipe='rocket-fuel'); ask(g, -60, -85, solid_fuel=100); hand(g, -60, -84, 'N'); hand(g, -59, -84, 'S', **limit('rocket-fuel', 300)); give(g, -59, -85)
# ---- what the scrap gives too much of is recycled to nothing above a kept stock, or the stores fill and the recyclers stop
def void(i, x, y, item, keep): g = f'f_void{i}'; F.add(g, 'recycler', x, y, 'N'); ask(g, x - 1, y + 3, **{item: 200}); hand(g, x - 1, y + 2, 'S', 'fast-inserter', **limit(item.replace('_', '-'), keep, '>')); F.add(g, 'active-provider-chest', x - 1, y - 3); return g
VOIDS = [void(i + 1, *a) for i, a in enumerate(((-61, -109, 'solid_fuel', 3000), (-58, -109, 'iron_plate', 3000), (-28, -96, 'steel_plate', 3000), (-60, -99, 'copper_cable', 2000), (-60, -91, 'low_density_structure', 2000)))]
g = 'f_port3'; F.add(g, 'roboport', -55, -111)
# ---- power: accumulators, rods, a few panels to start with
g = 'f_acc'; n = 0
for y in range(-90, -72, 2):
    for x in (-39, -37, -34, -32, -29, -27):
        if n < 100:
            try: F.add(g, 'accumulator', x, y); n += 1
            except Clash: pass
print('accumulators', n)
g = 'f_acc2'; n = 0
for x0, x1, y0, y1 in ((-72, -65, -118, -106), (-72, -65, -102, -97), (-24, -21, -108, -92), (-47, -40, -116, -113), (-40, -22, -74, -72), (-60, -56, -74, -72)):
    for y in range(y0, y1, 2):
        for x in range(x0, x1, 2):
            if n < 100:
                try: F.add(g, 'accumulator', x, y); n += 1
                except Clash: pass
print('accumulators more', n)
g = 'f_rods'; n = 0
for x, y in ((-68, -112), (-52, -128), (-40, -128), (-28, -126), (-26, -110), (-26, -98), (-26, -78), (-41, -79), (-64, -84), (-50, -104), (-44, -106), (-62, -118), (-42, -92), (-36, -114)):
    for q in ((0, 0), (1, 0), (0, 1), (1, 1), (-1, 0), (2, 2)):
        try: F.add(g, 'lightning-rod', x + q[0], y + q[1]); n += 1; break
        except Clash: pass
for x in range(-72, -18, 9):
    for y in range(-132, -72, 9):
        if n < 60 and all((x - a['x']) ** 2 + (y - a['y']) ** 2 > 36 for a in F.ents.values() if a['name'] == 'lightning-rod'):
            for q in ((0, 0), (1, 0), (0, 1), (-1, 0), (1, 1), (2, 1)):
                try: F.add(g, 'lightning-rod', x + q[0], y + q[1]); n += 1; break
                except Clash: pass
try: F.add(g, 'lightning-rod', -71, -105)
except Clash: print('no rod by the pump')
print('rods', n)
# ---- drills where the most scrap lies under them
best = []
for x in range(-70, -26):
    for y in range(-133, -74):
        a = sum(1 for i in range(-2, 3) for j in range(-2, 3) if ORE.get((x + i, y + j)) == 'scrap'); best.append((-a, x, y))
best.sort(); k = 0; F.poles_first = False
for a, x, y in best:
    if k >= 16 or a > -4: break
    for d in 'SNEW':
        dx, dy = D[d]; c = (x + 2 * dx, y + 2 * dy)
        if c in F.occ or c in F.block: continue
        try: F.add(f'f_drill{k + 1}', 'electric-mining-drill', x, y, d)
        except Clash: break
        give(f'f_drill{k + 1}', *c); k += 1; print('drill', x, y, d, -a); break
g = 'f_acm'; _k = 0      # two more accumulator makers, and room looked for by the code: ask, hand, machine, hand, give in one row
F.block |= {(x, y) for x in range(-50, -45) for y in range(-130, -72)} & set() 
for y in range(-128, -74):
    for x in range(-68, -26):
        if _k >= 2: break
        cs = [(x + i, y) for i in range(7)] + [(x + i, y + j) for i in (2, 3, 4) for j in (-1, 1)] + [(x, y + 1)]
        if any(c in F.occ or c in F.block for c in cs): continue
        ask(g, x, y, battery=50, iron_plate=20); hand(g, x + 1, y, 'W'); F.add(g, A2, x + 3, y, recipe='accumulator'); hand(g, x + 5, y, 'W', **limit('accumulator', 100)); give(g, x + 6, y); _k += 1; print('accumulator maker', x, y)
_k = 5
for y in range(-128, -76):      # three more recyclers of scrap, where one with its chests finds room
    for x in range(-66, -26):
        if _k >= 8: break
        cs = set(F.cells('recycler', x, y, 'N')) | {(x - 1, y + 3), (x - 1, y + 2), (x - 1, y - 3)}
        cs |= {(x - 2, y + 3), (x - 2, y - 3)}
        if any(c in F.occ or c in F.block for c in cs) or not any(abs(x - a) < 23 and abs(y - b) < 23 for a, b in ((-53, -109), (-44, -110), (-44, -86))): continue
        _k += 1; RECS.append(rec(_k, x, y)); print('recycler', x, y)
g = 'f_lds'; _k = 0      # light frames out of what the voids would eat: copper, steel, plastic
for y in range(-128, -74):
    for x in range(-68, -26):
        if _k >= 2: break
        cs = [(x + i, y) for i in range(7)] + [(x + i, y + j) for i in (2, 3, 4) for j in (-1, 1)] + [(x, y + 1)]
        if any(c in F.occ or c in F.block for c in cs) or not any(abs(x + 3 - a) < 21 and abs(y - b) < 23 for a, b in ((-53, -109), (-44, -110), (-44, -86))): continue
        ask(g, x, y, copper_plate=100, steel_plate=20, plastic_bar=30); hand(g, x + 1, y, 'W', 'fast-inserter'); F.add(g, A2, x + 3, y, recipe='low-density-structure'); hand(g, x + 5, y, 'W', 'fast-inserter', **limit('low-density-structure', 4000)); give(g, x + 6, y); _k += 1; print('frame maker', x, y)
GR = ['f_mall', 'f_boot', 'f_base', 'f_pad', 'f_polemaker', 'f_empmaker'] + RECS + ['f_rplas', 'f_rgear'] + ['f_sol', 'f_oil', 'f_el', 'f_pk', 'f_sp', 'f_sc', 'f_mall2', 'f_steam', 'f_rf', 'f_port3'] + VOIDS + ['f_silo', 'f_acc', 'f_acc2', 'f_rods', 'f_acm', 'f_lds'] + [f'f_drill{i + 1}' for i in range(k)]
for g in GR: F.autopole(g); 
for g in GR: F.connect(g)
for g in GR: F.write(g); u = F.unpowered(g); print(g, dict(Counter(F.ents[e]['name'] for e in F.groups[g])), 'UNPOWERED ' + str(u) if u else '')
print('nets', [len(v) for v in F.nets().values()])
if len(sys.argv) > 1: F.draw(*map(int, sys.argv[1].split(',')))
