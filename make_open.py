from spider import *
from make_boot import box, XO, CI, LINE_Y
import make_boot; make_boot.build(); make_boot.line()
dc = lambda n: "decon %d,%d,%d,%d" % box[n]
def fuel(cells, n): return "".join(f"  carry coal {n} in @{x},{y} --name burner-mining-drill\n" for x, y in cells)
COAL = [(30, -399), (34, -400), (30, -395), (34, -396)]; IRON = [c for k in range(3) for c in ((404, -1 + 4 * k), (408, -2 + 4 * k))]
P = f"""# The opening. The kit's three assemblers move from bench to bench; the spider sets burner drills at coal and iron, then lays the iron line.
from start
on keep repeat 20s when alert no-research do research automation electric-mining-drill logistics logistic-science-pack steel-processing
[ paste out/boot_frame.fkp @0,0 ghosts
  paste out/plant.fkp @0,0 ghosts
  paste out/hubs.fkp @0,0 ghosts
  paste out/a_kiln.fkp @0,0 ghosts
  paste out/a_gear.fkp @0,0 ghosts
  paste out/a_cable.fkp @0,0 ghosts
  when made stone-furnace >= 7
  {dc('kiln')}
  paste out/a_circuit.fkp @0,0 ghosts
  when made electronic-circuit >= 26
  {dc('circuit')}
  paste out/a_lab.fkp @0,0 ghosts
  when made lab >= 2
  {dc('lab')}
  paste out/a_circuit.fkp @0,0 ghosts
  when made copper-cable >= 200
  {dc('cable')}
  paste out/a_red.fkp @0,0 ghosts
  when made electronic-circuit >= 66
  {dc('circuit')}
  paste out/a_belts.fkp @0,0 ghosts
]
[ when research automation
  {dc('red')}
  paste out/a_maker.fkp @0,0 ghosts
  when made assembling-machine-1 >= 3
  {dc('maker')}
  paste out/a_red.fkp @0,0 ghosts
  when research electric-mining-drill
  paste out/a_drill.fkp @0,0 ghosts
]
[ when made automation-science-pack >= 60
  {dc('red')}
]
[ {ask({'burner-mining-drill': 10, 'coal': 150, 'storage-chest': 5, 'construction-robot': 10})}
  at +30s
  {go((30, -200), (28, -398))}
  p1: paste out/burn_coal.fkp @0,0 ghosts
  p2: paste out/burn_iron.fkp @0,0 ghosts
  when built p1
{fuel(COAL, 14)}  at +10s
  {go((200, -200), (402, 0))}
  when built p2
{fuel(IRON, 14)}  at +10s
  {go((200, -40), (14, 4))}
  {SP} requests clear construction-robot=10 trash=yes
  at 5m
  {go((30, -200), (28, -398))}
  decon 26,-404,40,-392
  when arrived kit-spider
  at +70s
  {go((14, 4))}
  when arrived kit-spider
  {ask({'coal': 90, 'construction-robot': 10, 'storage-chest': 2})}
  at +25s
  {go((200, -40), (406, 0))}
  when arrived kit-spider
{fuel(IRON, 15)}  decon 406,-2,406,-2
  decon 406,2,406,2
  decon 406,6,406,6
  at +80s
  paste out/burn_iron.fkp @0,0 ghosts
  at +15s
  {go((200, -40), (14, 4))}
  when arrived kit-spider
  {SP} requests clear construction-robot=10 trash=yes
  request @-6,-4 requester-chest iron-ore=20 copper-ore=10 coal=10
  when have transport-belt >= 445 and have electric-mining-drill >= 4
  {ask({'transport-belt': 460, 'electric-mining-drill': 4, 'medium-electric-pole': 46, 'construction-robot': 10})}
  at +40s
  l1: paste out/line_iron.fkp @0,0 ghosts
  """ + "\n  ".join(walk([(XO + 3, CI[0]), (XO + 3, LINE_Y + 3), (418, LINE_Y + 3)])) + f"""
  at +15s
  decon 400,-6,412,10
  at +70s
  {go((200, -40), (14, 4))}
  {SP} requests clear construction-robot=10 trash=yes
  save iron
]
end 26m
"""
open("open.plan", "w").write(P)
