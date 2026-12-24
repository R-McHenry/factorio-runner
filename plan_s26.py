from prog import *
import shop
from s16g import guns
FR = S(steel_plate=10, battery=20, electronic_circuit=30, electric_engine_unit=10)
SP = S(copper_plate=50, steel_plate=50, electronic_circuit=150)
if __name__ == "__main__": open("s26.plan", "w").write(f"""# day 18: the kit's hundred cells are burnt; six boilers on the copper furnaces' coal belt feed the six turbines left over from the kit
from s25b
{standing()}{shop.rules()}{guns()}{LIM}{SHELF}[ decon 47,45,47,45
  decon 54,45,54,45
  game --file lua/ghost.lua surface=nauvis {open('plant.txt').read()}
  at +90m
  paste out/ring2.fkp @0,0 ghosts force
]
{track('b4', [("offshore-pump", 1, S(electronic_circuit=4, iron_gear_wheel=4, pipe=4)), ("boiler", 7, S(stone_furnace=7, pipe=28)), ("solar-panel", 200, SP)])}{track('b1', [("flying-robot-frame", 500, FR)])}{track('b2', [("solar-panel", 200, SP)])}{track('b3', [("solar-panel", 200, SP)])}[ {hop('b5', 'copper-cable', copper_plate=200).strip()}
  {B('b5', 'copper-cable', 1500)}
]
[ at +2m
  game --file lua/lift.lua x=-48 y=-15
  at +2m
  game --file lua/lift.lua x=-48 y=-15 again=yes d=8
]
on robs repeat 5m when have logistic-robot >= 5 do carry logistic-robot 5 in @8,8 --name roboport
[ at +20m
  save s26a
  at +40m
  save s26b
  at +60m
  save s26c
  at +120m
  save s26d
  at +120m
  save s26e ]
end +12h
""")
