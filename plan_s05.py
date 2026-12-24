from hop import hop
from stock import held
from common import *
open("s05.plan", "w").write(f"""# day 5: first the wrong items off the belts of day 4, then the third iron row, brick, and three knots
from s04x
{ONS}{KEEP}{limits(a=(0,35,'transport-belt',1100), b=(1,36,'inserter',200), c=(0,37,'assembling-machine-1',40), d=(-1,36,'electric-mining-drill',30), e=(24,43,'underground-belt',80), f=(24,41,'splitter',20), g=(25,42,'lab',14))}[ {clean('f04','s04a').strip()}
  when built f04
  save s05a
  when {held('s05', 's04')}
  warn "the parts are there"
{open('out/s05.decon').read()}
  m: paste out/s05a.fkp @0,0 ghosts
  when built m
  at +3m
  save s05x
  stop
]
[ {hop('b4','long-handed-inserter',iron_plate=10,iron_gear_wheel=10,inserter=10).strip()}
  game --file lua/limit.lua 29 26 long-handed-inserter 80
]
[ {hop('b5','small-electric-pole',wood=20,copper_cable=20).strip()}
  game --file lua/limit.lua 25 31 small-electric-pole 80
]
[ at 149m
  save s05x ]
end 150m
""")
