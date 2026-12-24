from hop import hop
from common import *
from plan_s10 import guns, SHELF, B
stray = "\n".join(l for l in open("out/f10.decon").read().split("\n") if "39," not in l.split()[1].split(",", 1)[1][:3] and ",40," not in l)
if __name__ == "__main__": open("s10c.plan", "w").write(f"""# day 10, second part: sixteen pipes had kept their crude when they became water pipes, and every refinery stood behind them
from s10c
{ONS}{KEEP}{chr(10).join(guns)}
on spent repeat 60m when time >= 5h do carry depleted-uranium-fuel-cell 40 out @-12,-14 --name nuclear-reactor
on conc1 repeat 4m when time >= 7h55m do carry iron-ore 20 in @-4,-68 --name assembling-machine-2
on conc2 repeat 4m when time >= 7h55m do carry stone-brick 100 in @-4,-68 --name assembling-machine-2
[ {open('out/crude.decon').read().strip()}
{stray}
  decon 33,-52,33,-52
  paste out/s10port.fkp @0,0 ghosts
  at +110s
  paste out/s10a.fkp @0,0 ghosts
  paste active-provider-chest @33,-52 N ghosts
  at +5m
  {LIM.strip()}
  {SHELF.strip()}
  save s10d
]
[ when made rocket-silo >= 1
  warn "a silo"
  paste out/s10silo.fkp @0,0 ghosts
  {hop('b1', 'solar-panel', copper_plate=50, steel_plate=50, electronic_circuit=150).strip()}
  {B('b1','solar-panel',14)}
  save silo
  when made solar-panel >= 14
  {hop('b1', 'electric-furnace', steel_plate=20, advanced_circuit=10, stone_brick=20).strip()}
  {B('b1','electric-furnace',2)}
  when made electric-furnace >= 2
  {hop('b1', 'crusher', steel_plate=30, electric_engine_unit=30, low_density_structure=60).strip()}
  {B('b1','crusher',4)}
]
[ when made space-platform-starter-pack >= 1
  warn "a starter pack"
  {hop('b3', 'asteroid-collector', processing_unit=10, electric_engine_unit=16, low_density_structure=40).strip()}
  {B('b3','asteroid-collector',5)}
]
[ at 779m
  save s10x ]
end 780m
""")
