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
W.belt('fe_belt', [(-10, 87), (-10, 58)], 'E')
smelt_out('fe_belt', -9, 58, 3, 30)
P('fe_main', (-9, 29), 'N', (0, 36), 'E', avoid=[(-9, 27), (-9, 26)])
W.belt('fe_main', [(1, 36), (30, 36)])
for i, x in enumerate((18, 21, 24)):
    hand('fe_main', x, 37, 'N', **limit('iron-plate', 400)); W.add('fe_main', 'passive-provider-chest', x, 38)
# coal: mine row y=54
W.belt('co_belt', [(59, 54), (33, 54)])
for x in (36, 39):
    for y, d in ((52, 'S'), (56, 'N')): W.add('co1', 'electric-mining-drill', x, y, d)
COALSPLIT = (2, 60)
P('co_belt', (32, 54), 'W', (3, 60), 'W', avoid=[(x, y) for x in range(5, 13) for y in range(40, 50)])
W.add('co_belt', 'splitter', 2, 59, 'W')      # cells 2,59 and 2,60
P('co_belt', (1, 59), 'W', (-8, 58), 'W', avoid=[(1, 60), (0, 60)])
W.autopole('co1')
for y in (67, 70, 73): 
    for dx, d in ((-2, 'E'), (2, 'W')): W.add('fe_mine1', 'electric-mining-drill', -10 + dx, y, d)
W.autopole('fe1'); W.autopole('fe_mine1'); W.autopole('fe_main')
