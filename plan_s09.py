from hop import hop
from stock import held
from common import *
guns = [l for l in open("s08.plan").read().split("\n") if l.startswith("on g")]
open("s09.plan", "w").write(f"""# day 9: what a rocket is made of
from s08w
{ONS}{KEEP}{chr(10).join(guns)}
on spent repeat 60m when time >= 5h do carry depleted-uranium-fuel-cell 40 out @-12,-14 --name nuclear-reactor
on conc1 repeat 4m when time >= 7h12m do carry iron-ore 20 in @-4,-68 --name assembling-machine-2
on conc2 repeat 4m when time >= 7h12m do carry stone-brick 100 in @-4,-68 --name assembling-machine-2
{LIM}[ when {held('s09', 's08')}
  warn "the parts are there"
{open('out/s09.decon').read()}
  at +100s
  s09a: paste out/s09a.fkp @0,0 ghosts
  at +5m
  {LIM.strip()}
  {limits(a=(17,-69,'processing-unit',600), b=(16,-67,'processing-unit',600), c=(-48,-12,'electric-engine-unit',400), d=(28,-58,'rocket-fuel',300), e=(32,-58,'low-density-structure',400), f=(0,-61,'concrete',1500)).strip()}
  save s09a
]
[ when research rocket-silo and time >= 7h30m
  {hop('b1', 'rocket-silo', steel_plate=1000, concrete=1000, pipe=100, processing_unit=200, electric_engine_unit=200).strip()}
  warn "the bench waits for a silo's parts"
  when made rocket-silo >= 1
  warn "a silo"
  save silo
]
[ at 427m
  save s09x ]
end 428m
""")
