from hop import hop
open("s04.plan", "w").write(f"""# day 4: green science, steel, eight more labs. The benches make what the knot does not: small poles, long hands, undergrounds
from s03
{open('ons.txt').read()}m: paste out/s04a.fkp @0,0 ghosts
[ {hop('b5','small-electric-pole',wood=20,copper_cable=20).strip()}
  game --file lua/limit.lua 25 31 small-electric-pole 60
  when made small-electric-pole >= 60
{hop('b5','underground-belt',iron_plate=20,transport_belt=10)}
  game --file lua/limit.lua 25 31 underground-belt 20
  when made underground-belt >= 70
{hop('b5','transport-belt',iron_plate=10,iron_gear_wheel=10)}
  game --file lua/limit.lua 25 31 transport-belt 100
]
[ {hop('b4','long-handed-inserter',iron_plate=10,iron_gear_wheel=10,inserter=10).strip()}
  game --file lua/limit.lua 29 26 long-handed-inserter 40
  when made long-handed-inserter >= 80
{hop('b4','splitter',iron_plate=10,electronic_circuit=10,transport_belt=8)}
  game --file lua/limit.lua 29 26 splitter 10
]
[ research logistics logistic-science-pack steel-processing gun-turret stone-wall military fast-inserter
  when built m
  save s04
  stop
]
end 85m
""")
