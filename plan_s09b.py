from hop import hop
from stock import held
from common import *
guns = [l for l in open("s08.plan").read().split("\n") if l.startswith("on g")]
open("s09b.plan", "w").write(f"""# day 9, second part
from s09a
{ONS}{KEEP}{chr(10).join(guns)}
on spent repeat 60m when time >= 5h do carry depleted-uranium-fuel-cell 40 out @-12,-14 --name nuclear-reactor
on conc1 repeat 4m when time >= 7h do carry iron-ore 20 in @-4,-68 --name assembling-machine-2
on conc2 repeat 4m when time >= 7h do carry stone-brick 100 in @-4,-68 --name assembling-machine-2
{LIM}[ # ten belts of coal lie a column beyond every roboport: red circuits come off a belt, a bench makes two roboports of them
  decon 24,-61,55,-61
  at +100s
  paste out/s09a.fkp @0,0 ghosts
  {hop('b2', 'roboport', steel_plate=90, iron_gear_wheel=90, advanced_circuit=90).strip()}
  when made roboport >= 1
  paste out/s10port.fkp @0,0 ghosts
  at +3m
  {LIM.strip()}
  {limits(a=(17,-69,'processing-unit',600), b=(16,-67,'processing-unit',600), c=(-48,-12,'electric-engine-unit',400), d=(28,-58,'rocket-fuel',300), e=(32,-58,'low-density-structure',400), f=(0,-61,'concrete',1500)).strip()}
  save s09b
]
[ when research rocket-silo and time >= 7h30m
  {hop('b1', 'rocket-silo', steel_plate=1000, concrete=1000, pipe=100, processing_unit=200, electric_engine_unit=200).strip()}
  warn "the bench waits for a silo's parts"
  when made rocket-silo >= 1
  warn "a silo"
  save silo
]
[ at 539m
  save s09x ]
end 540m
""")
