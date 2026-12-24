# ---- the ship: hold, guns fed by hands from the hold, two bays, three direct chains (chunk -> crusher -> chemical plant), two thrusters
S = World('space.txt'); S.block |= {(x, y) for x in range(-60, 61) for y in range(-60, 61) if not (-15 <= x <= 21 and -9 <= y <= 24)}
for x in range(-4, 4):
    for y in range(-4, 4): S.block.add((x, y))
SA = lambda *a, **k: S.add('s', *a, **k)
SA('medium-electric-pole', -2, -5)
for x in (-3, -1, 1, 3): SA('inserter', x, -5, 'S'); SA('gun-turret', x, -6)                       # bow
for x in (-3, -1, 1, 3): SA('inserter', x, 4, 'N'); SA('gun-turret', x, 6)
SA('inserter', -5, -3, 'E'); SA('gun-turret', -6, -3, 'W'); SA('inserter', 4, -3, 'W'); SA('gun-turret', 5, -3, 'E')
SA('cargo-bay', -6, 2)
# magazines out of asteroids: east line straight into the hold
SA('inserter', 4, 1, 'E'); SA(A2, 6, 1, recipe='firearm-magazine'); SA('inserter', 8, 1, 'E'); SA('electric-furnace', 10, 1); SA('inserter', 12, 1, 'E')
SA('crusher', 14, 1, recipe='metallic-asteroid-crushing'); SA('inserter', 15, 1, 'E'); SA('asteroid-collector', 17, 1, 'E', **chunk('metallic')); SA('inserter', 13, -1, 'S', **filt('metallic-asteroid-chunk'))
S.block |= {(13, -2), (14, -2), (15, -2)} | {(x, y) for x in (19, 20, 21) for y in (0, 1, 2)}
for x, y in [(x, y) for x in (-13, -10) for y in (-4, -1, 2)] + [(9, -4), (12, -4), (9, -7), (12, -7), (10, 5), (13, 5)]: SA('solar-panel', x, y)
def chain(y, sx, kind, recipe, up):
    """collector outside, crusher, plant towards the middle; sx = -1 west, 1 east; the crusher's returned chunk goes overboard"""
    o, i = ('W', 'E') if sx < 0 else ('E', 'W'); X = lambda k: k if sx > 0 else -k
    SA('asteroid-collector', X(11), y, o, **chunk(kind)); SA('inserter', X(9), y, o)
    SA('crusher', X(7), y, 'E', recipe=kind + '-asteroid-crushing'); SA('inserter', X(5), y, o)
    if up: SA('inserter', X(7), y - 2, 'S', **filt(kind + '-asteroid-chunk')); S.block.add((X(7), y - 3))
    else: SA('inserter', X(7), y + 1, 'N', **filt(kind + '-asteroid-chunk')); S.block.add((X(7), y + 2))
    for k in range(13, 15): S.block |= {(X(k), y + j) for j in (-1, 0, 1)}
    return X(3)
A1 = chain(9, -1, 'metallic', 'thruster-oxidizer', True); A2_ = chain(9, 1, 'carbonic', 'thruster-fuel', True); A3 = chain(14, -1, 'oxide', 'ice-melting', False)
SA('chemical-plant', A1, 9, 'E', recipe='thruster-oxidizer'); SA('chemical-plant', A2_, 9, 'W', recipe='thruster-fuel'); SA('chemical-plant', A3, 14, 'W', recipe='ice-melting')
for c in ((-1, 8), (0, 8), (1, 8), (0, 9), (0, 10), (0, 11), (0, 12), (0, 13), (-1, 13)): SA('pipe', *c)
SA('thruster', -5, 20); SA('thruster', 7, 20)
S.block |= {(x, y) for x in range(-9, 11) for y in range(23, 40)}
FP = {(-8, 18), (-3, 20), (4, 18), (9, 20)}; OP = {(-8, 20), (-3, 18), (4, 20), (9, 18)}      # the thrusters' ports: fuel, oxidizer
SA('storage-tank', 8, 14); SA('storage-tank', 2, 15, 'E')
def Q(a, da, b, db, mine):
    try: S.path('s', a, da, b, db, kind='pipe', avoid=(FP | OP) - mine)
    except Clash as e: print(e); S.draw(-16, 6, 16, 24)
Q((5, 10), 'E', (7, 12), 'S', FP); Q((9, 16), 'S', (9, 20), 'W', FP); Q((-5, 10), 'W', (1, 17), 'N', OP)
Q((4, 18), 'W', (-3, 20), 'W', FP)
SA('pipe', -3, 18)
SA('pipe', 4, 14); SA('pipe-to-ground', 4, 15, 'N'); SA('pipe-to-ground', 4, 19, 'S'); SA('pipe', 4, 20)
SA('medium-electric-pole', -15, -1); S.autopole('s')
print('ship poles', len(S.poles), 'unpowered', S.unpowered('s')); S.draw(-16, -9, 16, 24)
SHIP = [(e['name'], e['x'], e['y'], e['d'], e['a']) for e in S.ents.values()]
space_file('ship', SHIP, [(-5, y) for y in range(12, 16)] + [(4, y) for y in range(16, 19)])     # an underground needs floor above its whole way
from collections import Counter
print(Counter(e[0] for e in SHIP))
