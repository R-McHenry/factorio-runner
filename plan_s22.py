import grow; grow.gone('s17', 's16')
from prog import *
import shop
from s16g import guns
from stock import held
DR = "18,-217 21,-217 27,-217 18,-213 21,-213 27,-213 20,-210 26,-210 29,-210 20,-206 23,-206 26,-206 29,-206".split()
MOD = "".join(f"  when have speed-module >= 3\n  carry speed-module 3 in @{c} --name electric-mining-drill\n  at +2m\n" for c in DR)
FR = S(steel_plate=10, battery=20, electronic_circuit=30, electric_engine_unit=10); LR = S(flying_robot_frame=20, advanced_circuit=40); FL = S(steel_plate=200, copper_cable=200)
if __name__ == "__main__": open("s22.plan", "w").write(f"""# day 17: a belt of iron for the red packs' gears, a plate store by the workshop, a plant for explosives; modules for the copper drills
from s21y
{standing()}{shop.rules()}{guns()}{LIM}{SHELF}[ when {held('s17', 's16')}
  warn "the parts are there"
{open('out/s17.decon').read()}
  at +110s
  paste out/s17a.fkp @0,0 ghosts force
  paste out/mini.fkp @0,0 ghosts force
  at +5m
  {LIM.strip()}
  {SHELF.strip()}
]
[ {MOD.strip()}
  warn "modules are in"
]
[ at +1m
  game --file lua/lists.lua name=meatball spidertron=1 roboport=1 cargo-landing-pad=1 solar-panel=24 medium-electric-pole=16 storage-chest=4 construction-robot=50 logistic-robot=20 pumpjack=1 assembling-machine-2=4 pipe=60 pipe-to-ground=10 inserter=6 refined-concrete=20 lubricant-barrel=2 steel-plate=200 electronic-circuit=100 advanced-circuit=20 electric-engine-unit=20 electric-mining-drill=2 gun-turret=10 firearm-magazine=1000 steel-chest=2
]
{track('b1', [("flying-robot-frame", 100, FR), ("logistic-robot", 40, LR), ("solar-panel", 30, S(copper_plate=50, steel_plate=50, electronic_circuit=150)), ("flying-robot-frame", 160, FR), ("logistic-robot", 100, LR)])}{track('b2', [("space-platform-foundation", 400000, FL)])}{track('b3', [("cargo-landing-pad", 2, S(steel_plate=25, concrete=200, processing_unit=10)), ("roboport", 15, S(steel_plate=45, iron_gear_wheel=45, advanced_circuit=45)), ("speed-module", 42, S(electronic_circuit=50, advanced_circuit=50)), ("cargo-landing-pad", 3, S(steel_plate=25, concrete=200, processing_unit=10)), ("space-platform-foundation", 400000, FL)])}{track('b4', [("space-platform-foundation", 400000, FL)])}[ {hop('b5', 'copper-cable', copper_plate=200).strip()}
  {B('b5', 'copper-cable', 1500)}
]
on robs repeat 5m when have logistic-robot >= 5 do carry logistic-robot 5 in @8,8 --name roboport
on mail repeat 10m when time >= 11h do game --file lua/cancel.lua
[ at +60m
  save s22a
  at +120m
  save s22b
  at +180m
  save s22c ]
end +181m
""")
