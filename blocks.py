"""The city's blocks, each a function of its place (column, row)."""
from busblock import *
def smelter(bi, bj, ore='iron-ore', out='iron-plate', n=24, furnace='steel-furnace', hand='fast-inserter', pairs=1):
    """pairs=2: a second ore station in the east and a second pair of rows, each pair to a wagon of its own"""
    b = Block(bi, bj, tier=RED, hand=hand)
    b.station_in('W', ['coal'], tier=YELLOW); b.station_in('N', [ore])
    if pairs == 2: b.station_in('E', [ore + '#2'])
    b.furnaces(ore, 'coal', out, n=n, furnace=furnace)
    if pairs == 2: b.furnaces(ore + '#2', 'coal', out + '#2', n=n, furnace=furnace); return b.build([out, out + '#2'])
    return b.build([out])
def redgreen(bi, bj):
    b = Block(bi, bj)
    b.station_in('W', ['copper-plate', 'electronic-circuit']); b.station_in('N', ['iron-plate'], tier=RED)
    b.row('iron-gear-wheel', 5, ['iron-plate'], outhand='fast-inserter', inserter='fast-inserter')
    b.row('automation-science-pack', 13, ['copper-plate', 'iron-gear-wheel'])
    b.row('transport-belt', 1, ['iron-plate', 'iron-gear-wheel'], outhand='fast-inserter', inserter='fast-inserter')
    b.row('inserter', 3, ['iron-plate', 'iron-gear-wheel', 'electronic-circuit'], inserter='fast-inserter')
    b.row('logistic-science-pack', 14, ['inserter', 'transport-belt'])
    return b.build(['automation-science-pack', 'logistic-science-pack'])
def circuits(bi, bj, n=14, rows=2):
    b = Block(bi, bj, tier=YELLOW)
    b.station_in('W', ['iron-plate']); b.station_in('N', ['copper-plate'], tier=RED)
    o = ['electronic-circuit', 'electronic-circuit#2'][:rows]
    for k in o: b.circuits(n, out=k, out_tier=RED)
    return b.build(o)
def redcircuits(bi, bj):
    """100 a minute and more: cable, then red circuits; a second thing it makes nothing of"""
    b = Block(bi, bj)
    b.station_in('W', ['copper-plate', 'plastic-bar']); b.station_in('N', ['electronic-circuit'])
    b.row('copper-cable', 5, ['copper-plate'], inserter='fast-inserter', outhand='fast-inserter')
    b.row('advanced-circuit', 15, ['copper-cable', 'electronic-circuit', 'plastic-bar'], out='advanced-circuit')
    b.row('advanced-circuit', 15, ['copper-cable', 'electronic-circuit', 'plastic-bar'], out='advanced-circuit#2')
    return b.build(['advanced-circuit', 'advanced-circuit#2'])
def blue(bi, bj):
    """100 a minute: engines from steel and iron, packs from engines, red circuits and sulfur"""
    b = Block(bi, bj)
    b.station_in('W', ['advanced-circuit', 'sulfur']); b.station_in('N', ['iron-plate', 'steel-plate'])
    b.row('iron-gear-wheel', 1, ['iron-plate'], inserter='fast-inserter', outhand='fast-inserter')
    b.row('pipe', 2, ['iron-plate'], inserter='fast-inserter', outhand='fast-inserter')
    b.row('engine-unit', 15, ['steel-plate', 'iron-gear-wheel', 'pipe'])
    b.row('engine-unit', 9, ['steel-plate', 'iron-gear-wheel', 'pipe'])
    b.row('chemical-science-pack', 14, ['engine-unit', 'advanced-circuit', 'sulfur'])
    b.row('chemical-science-pack', 14, ['engine-unit', 'advanced-circuit', 'sulfur'])
    return b.build(['chemical-science-pack'])
def purple(bi, bj):
    """100 a minute: rails, electric furnaces and productivity modules, all from the start"""
    b = Block(bi, bj)
    b.station_in('W', ['stone', 'stone-brick']); b.station_in('N', ['steel-plate', 'iron-plate']); b.station_in('E', ['electronic-circuit', 'advanced-circuit'])
    b.row('iron-stick', 4, ['iron-plate'], inserter='fast-inserter', outhand='fast-inserter')
    b.row('rail', 8, ['stone', 'steel-plate', 'iron-stick'], inserter='fast-inserter')
    b.row('electric-furnace', 4, ['steel-plate', 'stone-brick', 'advanced-circuit'])
    b.row('productivity-module', 12, ['electronic-circuit', 'advanced-circuit'])
    b.row('production-science-pack', 12, ['rail', 'electric-furnace', 'productivity-module'], inserter='fast-inserter')
    return b.build(['production-science-pack'])
