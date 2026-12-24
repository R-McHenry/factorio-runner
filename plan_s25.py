from prog import *
import shop
from s16g import guns
FR = S(steel_plate=10, battery=20, electronic_circuit=30, electric_engine_unit=10)
RP = S(steel_plate=45, iron_gear_wheel=45, advanced_circuit=45); SP = S(copper_plate=50, steel_plate=50, electronic_circuit=150); SM = S(electronic_circuit=50, advanced_circuit=50)
if __name__ == "__main__": open("s25.plan", "w").write(f"""# the crew first, the ring in thirds, the landing's load, and the ship away
from s22r
{standing()}{shop.rules()}{guns()}{LIM}{SHELF}{shop.recipes()}[ at +1m
  game --file lua/lists.lua name=meatball refined-concrete=20 roboport=2 construction-robot=15 lubricant-barrel=2 storage-chest=1 solar-panel=10
  game --file lua/queue.lua physical-projectile-damage-4 weapon-shooting-speed-4 logistic-system military-3 production-science-pack
]
[ at +2m
  recipe @62,9 assembling-machine-2 barrel
  carry steel-plate 4 in @62,9 --name assembling-machine-2
  at +2m
  carry barrel 4 out @62,9 --name assembling-machine-2
  when have barrel >= 2
  recipe @62,9 assembling-machine-2 flying-robot-frame
  recipe @-18,-28 assembling-machine-2 lubricant-barrel
  carry barrel 4 in @-18,-28 --name assembling-machine-2
  at +8m
  recipe @-18,-28 assembling-machine-2 electric-engine-unit
]
{track('b1', [("storage-chest", 4, S(steel_chest=4, electronic_circuit=12, advanced_circuit=4)), ("flying-robot-frame", 400, FR)])}{track('b2', [("roboport", 20, RP), ("solar-panel", 200, SP)])}{track('b3', [("solar-panel", 200, SP)])}{track('b4', [("solar-panel", 60, SP)])}[ {hop('b5', 'copper-cable', copper_plate=200).strip()}
  {B('b5', 'copper-cable', 1500)}
]
[ carry speed-module 2 in @6,-10 --name pumpjack
  carry speed-module 2 in @11,-10 --name pumpjack
  carry speed-module 2 in @16,-10 --name pumpjack
]
[ at +15m
  paste out/ring0.fkp @0,0 ghosts force
  at +40m
  paste out/ring1.fkp @0,0 ghosts force
  at +40m
  paste out/ring2.fkp @0,0 ghosts force
]
on robs repeat 5m when have logistic-robot >= 5 do carry logistic-robot 5 in @8,8 --name roboport
[ at +30m
  save s25a
  at +30m
  save s25b
  at +60m
  save s25c
  at +60m
  save s25d ]
end +181m
""")
