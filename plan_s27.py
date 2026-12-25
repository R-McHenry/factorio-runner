from prog import *
import shop
from s16g import guns
FR = S(steel_plate=10, battery=20, electronic_circuit=30, electric_engine_unit=10); LR = S(flying_robot_frame=20, advanced_circuit=40)
SP = S(copper_plate=50, steel_plate=50, electronic_circuit=150)
D = "/tmp/keystone/lua/spider.lua drop platform=meatball over=vulcanus ship=meatball"
if __name__ == "__main__": open("s27.plan", "w").write(f"""# to Vulcanus and straight home: what goes down goes in the minute the ship is there
from s26go
{standing()}{shop.rules()}{guns()}{LIM}{SHELF}{track('b1', [("flying-robot-frame", 500, FR)])}{track('b2', [("solar-panel", 200, SP)])}{track('b3', [("solar-panel", 200, SP)])}{track('b4', [("solar-panel", 200, SP)])}[ {hop('b5', 'copper-cable', copper_plate=200).strip()}
  {B('b5', 'copper-cable', 1500)}
]
[ at +10s
  game --file ../spine/lua/route.lua name=meatball nauvis:firearm-magazine>900 vulcanus:spidertron<1,refined-concrete<1,advanced-circuit<1,electronic-circuit<1 
]
on land1 repeat 1m when time >= 1h do game --file {D} aboard=spidertron:1 x=98 y=-56 spiders=1 construction-robot=42 logistic-robot=1 steel-chest=2 storage-chest=3 cargo-landing-pad=1 roboport=2 solar-panel=22 medium-electric-pole=16 pipe=60
on land2 repeat 1m when time >= 1h do game --file {D} aboard=refined-concrete:20 x=98 y=-59 spiders=0 pipe-to-ground=10 inserter=6 transport-belt=36 assembling-machine-2=4 pumpjack=1 electric-mining-drill=2 refined-concrete=30 lubricant-barrel=2 steel-plate=192 gun-turret=8
on land3 repeat 1m when time >= 1h do game --file {D} aboard=advanced-circuit:20 x=98 y=-53 spiders=0 advanced-circuit=20 electric-engine-unit=20 carbon=130 iron-plate=50 electronic-circuit=100
on robs repeat 5m when have logistic-robot >= 5 do carry logistic-robot 5 in @8,8 --name roboport
[ at +20m
  save s27a
  at +40m
  save s27b
  at +60m
  save s27c
  at +120m
  save s27d
  at +120m
  save s27e ]
end +12h
""")
