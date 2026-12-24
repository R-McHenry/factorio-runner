"""Robots at the seed: one refinery on advanced oil, lubricant, acid, batteries, electric engines, frames, robots."""
from cluster import *
def parts():
    L = Layout()
    def pipes(cs):
        for c in cs: L.at('pipe', *c)
    def under(a, b, da, db): L.at('pipe-to-ground', *a, d=da); L.at('pipe-to-ground', *b, d=db)
    # water to the second refinery
    pipes([(23, y) for y in range(-22, -13)] + [(x, -14) for x in range(19, 23)] + [(15, -14), (15, -15)]); under((18,-14), (16,-14), E, W)
    # heavy and light oil out under the gas main
    under((14,-21), (14,-29), S, N); under((16,-21), (16,-30), S, N)
    pipes([(14, -30)]); L.at('chemical-plant', 12, -33, 3, 3, S, recipe='lubricant'); pipes([(14, y) for y in range(-38, -33)])
    L.at('storage-tank', 16, -33, 3, 3, E)
    # acid
    pipes([(24, y) for y in range(-29, -23)] + [(23, -29), (22, -29)])
    L.at('inserter', 21, -29, d=S); L.at('chemical-plant', 20, -32, 3, 3, S, recipe='sulfuric-acid')
    L.at('inserter', 23, -31, d=E); L.at('iron-chest', 24, -31)
    pipes([(22, y) for y in range(-38, -32)] + [(21, -38), (20, -38), (19, -38)])
    # batteries, engines, frames, robots round one requester
    L.at('requester-chest', 17, -40, request_filters=reqs({'iron-plate': 20, 'copper-plate': 20, 'electronic-circuit': 20, 'engine-unit': 10, 'steel-plate': 10, 'battery': 10, 'electric-engine-unit': 10, 'flying-robot-frame': 10, 'advanced-circuit': 10}))
    L.at('inserter', 17, -39, d=N); L.at('chemical-plant', 16, -38, 3, 3, E, recipe='battery'); L.at('inserter', 17, -35, d=N, control_behavior=limit('battery', 200)); L.at('storage-chest', 17, -34)
    L.at('inserter', 16, -40, d=E); L.at('assembling-machine-2', 13, -41, 3, 3, S, recipe='electric-engine-unit'); L.at('inserter', 12, -40, d=E, control_behavior=limit('electric-engine-unit', 100)); L.at('storage-chest', 11, -40)
    L.at('inserter', 18, -40, d=W); L.at('assembling-machine-2', 19, -41, 3, 3, recipe='flying-robot-frame'); L.at('inserter', 22, -40, d=W, control_behavior=limit('flying-robot-frame', 100)); L.at('storage-chest', 23, -40)
    L.at('inserter', 17, -41, d=S); L.at('assembling-machine-2', 16, -44, 3, 3, recipe='construction-robot'); L.at('inserter', 15, -43, d=E, control_behavior=limit('construction-robot', 100)); L.at('storage-chest', 14, -43)
    return L
if __name__ == '__main__': print(parts().clash, parts().bill())
