from hop import hop
from common import *
guns = [l for l in open("s08.plan").read().split("\n") if l.startswith("on g")]
SHELF = limits(a=(17,-69,'processing-unit',900), c=(-48,-12,'electric-engine-unit',400), d=(29,-58,'rocket-fuel',200), e=(31,-58,'low-density-structure',400), f=(0,-61,'concrete',1500), g=(33,-51,'advanced-circuit',300))
B = lambda b, item, n: limits(x=(*{"b1": (29,3), "b2": (26,13), "b3": (26,20), "b4": (29,26), "b5": (25,31)}[b], item, n)).strip()
if __name__ == "__main__": open("s10.plan", "w").write(f"""# day 10: the silo, the pad, and what the station over Nauvis is made of
from s09c
{ONS}{KEEP}{chr(10).join(guns)}
on spent repeat 60m when time >= 5h do carry depleted-uranium-fuel-cell 40 out @-12,-14 --name nuclear-reactor
on conc1 repeat 4m when time >= 7h55m do carry iron-ore 20 in @-4,-68 --name assembling-machine-2
on conc2 repeat 4m when time >= 7h55m do carry stone-brick 100 in @-4,-68 --name assembling-machine-2
[ # strays off the belts and what the day takes up; then the whole drawing again
{open('out/f09.decon').read()}
{open('out/s10.decon').read()}
  at +110s
  paste out/s10a.fkp @0,0 ghosts
  at +5m
  {LIM.strip()}
  {SHELF.strip()}
  save s10a
]
[ when research rocket-silo
  at +10s
  {hop('b1', 'rocket-silo', steel_plate=1000, concrete=1000, pipe=100, processing_unit=200, electric_engine_unit=200).strip()}
  {B('b1','rocket-silo',1)}
  when made rocket-silo >= 1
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
[ at 7h56m
  {hop('b5', 'copper-cable', copper_plate=200).strip()}
  {B('b5','copper-cable',1000)}
  when research rocket-silo
  at +10s
  {hop('b2', 'space-platform-foundation', steel_plate=200, copper_cable=200).strip()}
  {B('b2','space-platform-foundation',400)}
  {hop('b4', 'space-platform-foundation', steel_plate=200, copper_cable=200).strip()}
  {B('b4','space-platform-foundation',400)}
  {hop('b3', 'cargo-landing-pad', steel_plate=25, concrete=200, processing_unit=10).strip()}
  {B('b3','cargo-landing-pad',1)}
  when made cargo-landing-pad >= 1
  paste out/s10pad.fkp @0,0 ghosts
  {hop('b3', 'space-platform-starter-pack', space_platform_foundation=60, steel_plate=20, processing_unit=20).strip()}
  {B('b3','space-platform-starter-pack',1)}
  when made space-platform-starter-pack >= 1
  warn "a starter pack"
  {hop('b3', 'asteroid-collector', processing_unit=10, electric_engine_unit=16, low_density_structure=40).strip()}
  {B('b3','asteroid-collector',5)}
]
[ at 659m
  save s10x ]
end 660m
""")
