from prog import *
import shop
from s16g import guns
DR = "18,-217 21,-217 27,-217 18,-213 21,-213 27,-213 20,-210 26,-210 29,-210 20,-206 23,-206 26,-206 29,-206".split()
MOD = "".join(f"  when have speed-module >= 3\n  carry speed-module 3 in @{c} --name electric-mining-drill\n  at +2m\n" for c in DR)
FR = S(steel_plate=10, battery=20, electronic_circuit=30, electric_engine_unit=10); LR = S(flying_robot_frame=20, advanced_circuit=40); FL = S(steel_plate=200, copper_cable=200)
if __name__ == "__main__": open("s23.plan", "w").write(f"""# the landing's load; more ports, robots and panels
from s22y
{standing()}{shop.rules()}{guns()}{LIM}{SHELF}[ at +1m
  game --file lua/lists.lua name=meatball roboport=2 cargo-landing-pad=1 solar-panel=24 storage-chest=2 construction-robot=40 logistic-robot=20 refined-concrete=20 lubricant-barrel=2 steel-plate=200 electronic-circuit=100 advanced-circuit=20 electric-engine-unit=20 gun-turret=10 spidertron=1 medium-electric-pole=16 steel-chest=2 assembling-machine-2=4 pumpjack=1 pipe=60 pipe-to-ground=10 inserter=6 electric-mining-drill=2
]
[ recipe @62,9 assembling-machine-2 storage-chest
  at +10s
  carry steel-chest 3 in @62,9 --name assembling-machine-2
  carry electronic-circuit 9 in @62,9 --name assembling-machine-2
  carry advanced-circuit 3 in @62,9 --name assembling-machine-2
  at +4m
  carry storage-chest 3 out @62,9 --name assembling-machine-2
  at +3m
  recipe @62,9 assembling-machine-2 iron-gear-wheel
]
{track('b1', [("flying-robot-frame", 200, FR), ("logistic-robot", 80, LR)])}{track('b2', [("roboport", 19, S(steel_plate=45, iron_gear_wheel=45, advanced_circuit=45)), ("speed-module", 60, S(electronic_circuit=50, advanced_circuit=50)), ("solar-panel", 200, S(copper_plate=50, steel_plate=50, electronic_circuit=150))])}{track('b3', [("construction-robot", 85, S(flying_robot_frame=20, electronic_circuit=40)), ("logistic-robot", 60, LR), ("construction-robot", 160, S(flying_robot_frame=20, electronic_circuit=40))])}{track('b4', [("solar-panel", 60, S(copper_plate=50, steel_plate=50, electronic_circuit=150))])}[ {hop('b5', 'copper-cable', copper_plate=200).strip()}
  {B('b5', 'copper-cable', 1500)}
]
[ when have speed-module >= 6
  carry speed-module 2 in @6,-10 --name pumpjack
  carry speed-module 2 in @11,-10 --name pumpjack
  carry speed-module 2 in @16,-10 --name pumpjack
]
on robs repeat 5m when have logistic-robot >= 5 do carry logistic-robot 5 in @8,8 --name roboport
on mail repeat 10m when time >= 11h do game --file lua/cancel.lua
[ at +60m
  save s23a
  at +120m
  save s23b
  at +180m
  save s23c ]
end +181m
""")
