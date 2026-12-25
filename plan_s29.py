from prog import *
import shop
from s16g import guns
FR = S(steel_plate=10, battery=20, electronic_circuit=30, electric_engine_unit=10); LR = S(flying_robot_frame=20, advanced_circuit=40)
SP = S(copper_plate=50, steel_plate=50, electronic_circuit=150)
if __name__ == "__main__": open("s29.plan", "w").write(f"""# day 18 once more, with guns round the coal plant first: the far east's plates by robot to the old rows' strand; Fulgora studied; crews for Vulcanus
from s27y
{standing()}{shop.rules()}{guns()}{LIM}{SHELF}{track('b1', [("passive-provider-chest", 12, S(steel_chest=8, electronic_circuit=24, advanced_circuit=8)), ("logistic-robot", 160, LR), ("flying-robot-frame", 500, FR)])}{track('b3', [("gun-turret", 700, S(iron_gear_wheel=100, copper_plate=100, iron_plate=200))])}{track('b2', [("roboport", 22, S(steel_plate=45, iron_gear_wheel=45, advanced_circuit=45)), ("solar-panel", 200, SP)])}{track('b4', [("steel-chest", 14, S(steel_plate=80)), ("solar-panel", 200, SP)])}[ {hop('b5', 'copper-cable', copper_plate=200).strip()}
  {B('b5', 'copper-cable', 1500)}
]
[ decon -16,-14,-16,-14
  decon -13,60,-13,60
  game --file lua/ghost.lua surface=nauvis gun-turret@-74,-14 gun-turret@-74,-8 gun-turret@-74,-2 gun-turret@-74,4 gun-turret@-74,10 gun-turret@-67,-18 gun-turret@-58,-17 gun-turret@-68,13
  at +8m
  game --file ../spine/lua/arm.lua -80,-24,-50,14 piercing-rounds-magazine=30
  at +20m
  game --file ../spine/lua/arm.lua -80,-24,-50,14 piercing-rounds-magazine=30
]
[ game --file lua/ghost.lua surface=nauvis {open('taps.txt').read().strip()}
  game --file lua/queue.lua planet-discovery-fulgora research-speed-4 productivity-module-2 speed-module-2
{open('out/s18.decon').read()}
  at +110s
  paste out/s18a.fkp @0,0 ghosts force
  at +3m
  game --file lua/ghost.lua surface=nauvis small-electric-pole@62.5,14.5 small-electric-pole@58.5,14.5 small-electric-pole@27.5,-57.5 small-electric-pole@285.5,-61.5
  at +2m
  {LIM.strip()}
  {SHELF.strip()}
]
on robs repeat 5m when have logistic-robot >= 5 do carry logistic-robot 5 in @8,8 --name roboport
[ at +30m
  save s29a
  at +60m
  save s29b
  at +120m
  save s29c
  at +120m
  save s29d
  at +180m
  save s29e ]
end +12h
""")
