"""The seed's smelter hall: lines of 24 stone furnaces, ore on one lane and coal on the other."""
from cluster import *
def line(Y, n=12, x0=-32, ore_from_west=True, furnace='stone-furnace', out=2, split=True, hand='inserter', end=None):
    L = Layout()
    if split: L.at('splitter', -37, Y+3, 2, 1, N)                 # coal trunk runs north on x=-37; this takes a share on x=-36
    L.path([(-36,Y+2),(-34,Y+2),(-34,Y+1)], last=N)
    if ore_from_west:
        L.at('underground-belt', -38, Y-2, d=E, type='input'); L.at('underground-belt', -35, Y-2, d=E, type='output')
        L.path([(-34,Y-2),(-34,Y-1)], last=S)
    L.belt(-34, Y, E, 2+2*n)
    for i in range(n):
        x = x0 + 2*i
        for fy, a, ad, b, bd in ((Y-3, Y-1, S, Y-4, S), (Y+2, Y+1, N, Y+4, N)):
            L.at(furnace, x, fy, 2, 2); L.at(hand, x, a, d=ad); L.at(hand, x, b, d=bd)
    X = x0 + 2*n + 1
    L.path([(x0, Y-5), (X, Y-5), (X, Y-1)], last=S); L.path([(x0, Y+5), (X, Y+5), (X, Y+1)], last=N)
    L.belt(X, Y, E, 6)
    if out:
        for i, (x, s) in enumerate([(X+2,-1),(X+4,-1),(X+2,1),(X+4,1)][:out]):
            L.at('fast-inserter', x, Y+s, d=N if s > 0 else S); L.at('passive-provider-chest', x, Y+2*s)
    # an inserter's direction is the side it takes from: the furnace row's hands take from the belt (inner) and from the furnace (outer)
    for e in L.ents:
        if e['name'] == hand:
            cy = e['position']['y']-.5
            e['direction'] = {Y-1: S, Y-4: S, Y+1: N, Y+4: N}[cy]
    return L
def drills(L, y, x_from, x_to, sides=(-1, 1)):
    """electric drills in pairs along an ore belt on row y, from x_from (east) to x_to (west)"""
    x = x_from
    while x - 2 >= x_to:
        for s in sides: L.at('electric-mining-drill', x-2, y-3 if s < 0 else y+1, 3, 3, S if s < 0 else N)
        x -= 3
