from prog import *
import shop
from s16g import guns
T = [("space-platform-starter-pack", 2, S(space_platform_foundation=60, steel_plate=20, processing_unit=20)), ("thruster", 1, S(steel_plate=20, processing_unit=20, electric_engine_unit=10)),
     ("cargo-bay", 2, S(steel_plate=40, processing_unit=10, low_density_structure=40)), ("crusher", 7, S(steel_plate=30, electric_engine_unit=30, low_density_structure=60)),
     ("firearm-magazine", 400000, S(iron_plate=200))]
if __name__ == "__main__": open("s18.plan", "w").write(f"""# the ship: its starter pack, its engine and its pieces from the benches; the floor by rocket
from s18
{standing()}{shop.rules()}{guns()}{LIM}{SHELF}
[ when have cargo-bay >= 2 and have thruster >= 1 and research electric-energy-distribution-2
  {hop('b3', 'substation', steel_plate=20, copper_cable=12, advanced_circuit=10).strip()}
  when made substation >= 1
  warn "all the ship's parts are made" ]
{track('b1', [("solar-panel", 30, S(copper_plate=50, steel_plate=50, electronic_circuit=150)), ("flying-robot-frame", 120, S(steel_plate=10, battery=20, electronic_circuit=30, electric_engine_unit=10)), ("construction-robot", 90, S(flying_robot_frame=20, electronic_circuit=40)), ("logistic-robot", 40, S(flying_robot_frame=20, advanced_circuit=40))])}
{track('b2', [("space-platform-foundation", 400000, S(steel_plate=200, copper_cable=200))])}{track('b3', T)}{track('b4', [("space-platform-foundation", 400000, S(steel_plate=200, copper_cable=200))])}{track('b5', [("small-electric-pole", 860, S(wood=40, copper_cable=40))] + PROG['b5'])}[ at +1m
  paste out/mini.fkp @0,0 ghosts force
  at +30s
  game --file lua/queue.lua planet-discovery-vulcanus electric-energy-distribution-2 physical-projectile-damage-3 weapon-shooting-speed-3 logistic-system
]

[ when made space-platform-starter-pack >= 2 and have space-platform-starter-pack >= 1
  game --file platform.lua create name=meatball
  when used space-platform-starter-pack >= 2
  warn "the meatball is up"
  at +2m
  game --file out/ship_floor.lua surface=platform-2
  at +40m
  paste out/ship.fkp @0,0 ghosts on platform-2
  game --file lua/meter.lua surface=platform-2 x=-2 y=-5
]
[ at +60m
  save s18a
  at +120m
  save s18b
  at +180m
  save s18c ]
end +181m
""")
