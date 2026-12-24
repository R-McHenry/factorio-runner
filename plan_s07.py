from hop import hop
from stock import held
from common import *
again = "\n".join(f"  when research {t}\n  at +5s\n  paste out/s07a.fkp @0,0 ghosts" for t in ("sulfur-processing", "advanced-circuit", "chemical-science-pack"))
open("s07.plan", "w").write(f"""# day 7: circuits were starving. A fifth iron row, circuits from three corners, eight more labs, better assemblers at the throats
from s06x
{ONS}{KEEP}{limits(a=(24,43,'underground-belt',220), b=(-26,-9,'assembling-machine-2',40), c=(24,41,'splitter',30))}[ when {held('s07', 's06')}
  warn "the parts are there"
{open('out/s07.decon').read()}
  at +100s
  paste out/s07a.fkp @0,0 ghosts
  at +6m
  save s07a
{again}
  warn "blue is known"
]
[ {hop('b5','small-electric-pole',wood=20,copper_cable=20).strip()}
  game --file lua/limit.lua 25 31 small-electric-pole 120 ]
[ at 249m
  save s07x ]
end 250m
""")
