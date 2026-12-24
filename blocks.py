"""The city's blocks, each a function of its place (column, row)."""
from busblock import *
def smelter(bi, bj, ore='iron-ore', out='iron-plate', n=24, furnace='steel-furnace', hand='fast-inserter'):
    b = Block(bi, bj, tier=RED, hand=hand)
    b.station_in('W', ['coal'], tier=YELLOW); b.station_in('N', [ore])
    b.furnaces(ore, 'coal', out, n=n, furnace=furnace); return b.build([out])
def redgreen(bi, bj):
    b = Block(bi, bj)
    b.station_in('W', ['copper-plate', 'electronic-circuit']); b.station_in('N', ['iron-plate'], tier=RED)
    b.row('iron-gear-wheel', 4, ['iron-plate'], outhand='fast-inserter', inserter='fast-inserter')
    b.row('automation-science-pack', 12, ['copper-plate', 'iron-gear-wheel'])
    b.row('transport-belt', 1, ['iron-plate', 'iron-gear-wheel'], outhand='fast-inserter', inserter='fast-inserter')
    b.row('inserter', 2, ['iron-plate', 'iron-gear-wheel', 'electronic-circuit'], inserter='fast-inserter')
    b.row('logistic-science-pack', 13, ['inserter', 'transport-belt'])
    return b.build(['automation-science-pack', 'logistic-science-pack'])
def circuits(bi, bj, n=14, rows=2):
    b = Block(bi, bj, tier=YELLOW)
    b.station_in('W', ['iron-plate']); b.station_in('N', ['copper-plate'], tier=RED)
    for _ in range(rows): b.circuits(n)
    return b.build(['electronic-circuit'])
