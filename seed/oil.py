"""The seed's oil: the kit's three wells, two refineries, one plastic and one sulfur plant; water from the lake."""
from cluster import *
def wells():
    L = Layout()
    for x in (5, 10, 15): L.at('pumpjack', x, -11, 3, 3)
    return L
def works():
    L = Layout(); p = set()
    p |= {(x, -12) for x in range(7, 18)} | {(x, y) for x in (10, 17) for y in (-13, -14, -15)}
    p |= {(x, y) for x in (11, 18) for y in (-21, -22)} | {(x, -23) for x in range(11, 21)} | {(x, -23) for x in range(22, 57)}
    for c in sorted(p): L.at('pipe', *c)
    for x in (7, 14): L.at('oil-refinery', x, -20, 5, 5, recipe='basic-oil-processing')
    L.at('offshore-pump', 57, -23, d=E)
    L.at('chemical-plant', 14, -26, 3, 3, S, recipe='plastic-bar'); L.at('chemical-plant', 20, -26, 3, 3, S, recipe='sulfur')
    L.at('requester-chest', 12, -25, request_filters=reqs({'coal': 40})); L.at('inserter', 13, -25, d=W)
    for x, it, n in ((15, 'plastic-bar', 2000), (21, 'sulfur', 600)):
        L.at('inserter', x, -27, d=S, control_behavior=limit(it, n)); L.at('storage-chest', x, -28)
    return L
