from hop import hop
open("s02.plan", "w").write(f"""# day 2: more benches; they make assemblers, hands, belts and drills for the first real noodle
from s01
{open('ons.txt').read()}[ game --file lua/limit.lua 29 3 iron-gear-wheel 200
  when made automation-science-pack >= 36
{hop('b3','electronic-circuit',iron_plate=10,copper_cable=30)}
  when have electronic-circuit >= 20 and have iron-gear-wheel >= 60
{hop('b1','assembling-machine-1',iron_plate=18,iron_gear_wheel=10,electronic_circuit=6)}
  game --file lua/limit.lua 29 3 assembling-machine-1 20
  when made assembling-machine-1 >= 2
{hop('b1','iron-gear-wheel',iron_plate=30)}
  game --file lua/limit.lua 29 3 iron-gear-wheel 200
  b45: paste out/s02a.fkp @0,0 ghosts
  when built b45
  recipe @27,26 assembling-machine-1 assembling-machine-1
  request @24,26 requester-chest iron-plate=18 iron-gear-wheel=10 electronic-circuit=6
  recipe @27,31 assembling-machine-1 automation-science-pack
  request @30,31 requester-chest copper-plate=5 iron-gear-wheel=5
  research electric-mining-drill logistics logistic-science-pack steel-processing
  when made assembling-machine-1 >= 16
{hop('b4','electric-mining-drill',iron_plate=20,iron_gear_wheel=10,electronic_circuit=6)}
  game --file lua/limit.lua 29 26 electric-mining-drill 20
  when made automation-science-pack >= 58
{hop('b5','transport-belt',iron_plate=10,iron_gear_wheel=10)}
  game --file lua/limit.lua 25 31 transport-belt 300
  when made electric-mining-drill >= 12
{hop('b4','inserter',iron_plate=10,iron_gear_wheel=10,electronic_circuit=10)}
  game --file lua/limit.lua 29 26 inserter 80
  when have transport-belt >= 290
{hop('b5','stone-furnace',stone=20)}
  game --file lua/limit.lua 25 31 stone-furnace 24
  when made stone-furnace >= 30 and have inserter >= 78
  save s02
  stop
]
end 60m
""")
