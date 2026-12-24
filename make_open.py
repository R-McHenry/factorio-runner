from spider import *
from make_boot import box
import make_boot; make_boot.build()
dc = lambda n: "decon %d,%d,%d,%d" % box[n]
P = f"""# The opening. The kit's three assemblers move from bench to bench; the spider sets burner drills at coal and iron, then lays the iron line.
from start
[ paste out/boot_frame.fkp @0,0 ghosts
  paste out/plant.fkp @0,0 ghosts
  paste out/hubs.fkp @0,0 ghosts
  paste out/a_gear.fkp @0,0 ghosts
  paste out/a_cable.fkp @0,0 ghosts
  paste out/a_kiln.fkp @0,0 ghosts
  when made stone-furnace >= 8
  {dc('kiln')}
  paste out/a_circuit.fkp @0,0 ghosts
  when made electronic-circuit >= 18
  {dc('circuit')}
  paste out/a_lab.fkp @0,0 ghosts
  when made lab >= 1
  {dc('lab')}
  research automation electric-mining-drill logistics
  paste out/a_circuit.fkp @0,0 ghosts
  when made copper-cable >= 170
  {dc('cable')}
  paste out/a_red.fkp @0,0 ghosts
  when made electronic-circuit >= 55
  {dc('circuit')}
  paste out/a_belts.fkp @0,0 ghosts
]
[ when research automation and made electronic-circuit >= 30
  paste out/a_maker.fkp @0,0 ghosts
]
[ when research electric-mining-drill
  paste out/a_drill.fkp @0,0 ghosts ]
[ {ask({'burner-mining-drill': 10, 'coal': 150, 'storage-chest': 5, 'construction-robot': 20})}
  at +40s
  {go((30, -200), (28, -398))}
  p1: paste out/burn_coal.fkp @0,0 ghosts
  p2: paste out/burn_iron.fkp @0,0 ghosts
  when built p1
"""
def fuel(cells): return "".join(f"  carry coal 15 in @{x},{y} --name burner-mining-drill\n" for x, y in cells)
P += fuel([(31, -399), (34, -400), (31, -395), (34, -396)])
P += f"""  at +10s
  {go((200, -200), (402, 0))}
  when built p2
"""
P += fuel([c for k in range(3) for c in ((405, -1 + 4 * k), (408, -2 + 4 * k))])
P += f"""  at +10s
  {go((200, -40), (14, 4))}
  save open1
]
end 9m
"""
open("open.plan", "w").write(P)
