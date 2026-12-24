from prog import *
import shop
from s16g import guns
T = [("cargo-landing-pad", 2, S(steel_plate=25, concrete=200, processing_unit=10)), ("roboport", 15, S(steel_plate=45, iron_gear_wheel=45, advanced_circuit=45)), ("space-platform-foundation", 400000, S(steel_plate=200, copper_cable=200))]
if __name__ == "__main__": open("s21.plan", "w").write(f"""# robots first, the ship goes on: its starter pack, its engine and its pieces from the benches; the floor by rocket
from s20y
{standing()}{shop.rules()}{guns()}{LIM}{SHELF}recipe @58,12 assembling-machine-2 electronic-circuit
recipe @62,12 assembling-machine-2 gun-turret
recipe @58,5 assembling-machine-2 piercing-rounds-magazine

{track('b1', [("flying-robot-frame", 100, S(steel_plate=10, battery=20, electronic_circuit=30, electric_engine_unit=10)), ("logistic-robot", 40, S(flying_robot_frame=20, advanced_circuit=40)), ("solar-panel", 30, S(copper_plate=50, steel_plate=50, electronic_circuit=150)), ("flying-robot-frame", 160, S(steel_plate=10, battery=20, electronic_circuit=30, electric_engine_unit=10)), ("logistic-robot", 100, S(flying_robot_frame=20, advanced_circuit=40))])}
{track('b2', [("space-platform-foundation", 400000, S(steel_plate=200, copper_cable=200))])}{track('b3', T)}{track('b4', [("space-platform-foundation", 400000, S(steel_plate=200, copper_cable=200))])}[ {hop('b5', 'copper-cable', copper_plate=200).strip()}
  {B('b5', 'copper-cable', 1500)}
]
[ at +1m
  paste out/mini.fkp @0,0 ghosts force
  at +30s
  game --file lua/queue.lua electric-energy-distribution-2 physical-projectile-damage-3 weapon-shooting-speed-3 logistic-system
]

[ when research electric-energy-distribution-2
  recipe @62,12 assembling-machine-2 substation
  at +1m
  carry steel-plate 10 in @62,12 --name assembling-machine-2
  carry copper-cable 6 in @62,12 --name assembling-machine-2
  carry advanced-circuit 5 in @62,12 --name assembling-machine-2
  when made substation >= 1
  carry substation 1 out @62,12 --name assembling-machine-2
  at +2m
  recipe @62,12 assembling-machine-2 gun-turret
]
on robs repeat 5m when have logistic-robot >= 5 do carry logistic-robot 5 in @8,8 --name roboport
on mail repeat 10m when time >= 11h do game --file lua/cancel.lua
[ at +60m
  save s21a
  at +120m
  save s21b
  at +180m
  save s21c ]
end +181m
""")
