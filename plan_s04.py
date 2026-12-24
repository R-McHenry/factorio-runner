from hop import hop
from stock import held
open("s04.plan", "w").write(f"""# day 4: green science, steel, eight more labs. First the parts, then the paste. The benches make what the knot does not
from s03
{open('ons.txt').read()}game --file lua/limit.lua 0 35 transport-belt 1000
game --file lua/limit.lua 1 36 inserter 200
game --file lua/limit.lua 0 37 assembling-machine-1 40
[ {hop('b5','small-electric-pole',wood=20,copper_cable=20).strip()}
  game --file lua/limit.lua 25 31 small-electric-pole 80
  when made small-electric-pole >= 66
{hop('b5','underground-belt',iron_plate=20,transport_belt=10)}
  game --file lua/limit.lua 25 31 underground-belt 60
  when have underground-belt >= 50
{hop('b5','stone-furnace',stone=20)}
  game --file lua/limit.lua 25 31 stone-furnace 24
]
[ {hop('b4','long-handed-inserter',iron_plate=10,iron_gear_wheel=10,inserter=10).strip()}
  game --file lua/limit.lua 29 26 long-handed-inserter 90
  when have long-handed-inserter >= 80
{hop('b4','splitter',iron_plate=10,electronic_circuit=10,transport_belt=8)}
  game --file lua/limit.lua 29 26 splitter 12
]
[ research logistics logistic-science-pack steel-processing gun-turret stone-wall military fast-inserter
  when {held('s04', 's03', skip=('lab',))}
  warn "the parts are there"
{open('out/s04.decon').read()}
  m: paste out/s04a.fkp @0,0 ghosts
  when built m
  save s04
  stop
]
[ at 94m
  save s04x ]
end 95m
""")
