import make_boot; make_boot.build()
from make_boot import box
dc = lambda n: "decon %d,%d,%d,%d" % box[n]
C = [(30, -399), (34, -400), (30, -395), (34, -396)]
fuel = "".join(f"  carry coal 14 in @{x},{y} --name burner-mining-drill\n" for x, y in C)
open("grow1.plan", "w").write(f"""# Growth, part one: the pits live off the iron line; the line north for coal and stone; the mall's west half.
from iron
on crawl repeat 5s when ghosts >= 0 do game --file lua/crawl.lua
on bar repeat 20s when ghosts >= 0 do game --file lua/bar.lua -7_-46=4 -3_-46=4 -4_-44=4 1_-44=20 -72_-31=10 -8_-9=10
on keep repeat 20s when alert no-research do research automation electric-mining-drill logistics logistic-science-pack steel-processing
[ paste out/taps.fkp @0,0 ghosts
  paste out/burn_coal.fkp @0,0 ghosts
{fuel}  paste out/port2.fkp @0,0 ghosts
  paste out/port3.fkp @0,0 ghosts
  game --file lua/trees.lua 105,-20,160,70
  {dc('belts')}
  paste out/a_belts.fkp @0,0 ghosts
  paste out/a_circuit.fkp @0,0 ghosts
  paste out/a_cable.fkp @0,0 ghosts
  when have wood >= 40
  paste out/a_poles.fkp @0,0 ghosts
  when have small-electric-pole >= 84
  {dc('poles')}
  at +5s
  decon 26,-404,40,-392
  when have transport-belt >= 640 and have electric-mining-drill >= 14
  paste out/line_north.fkp @0,0 ghosts
  paste out/taps_coal.fkp @0,0 ghosts
  paste out/a_poles.fkp @0,0 ghosts
  when ghosts <= 0
  at +20s
  save north
]
end +36m
""")
