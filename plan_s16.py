import grow; grow.gone('s16', 's15')
from prog import *
from stock import held
G = [l.strip() for l in open("guns5.txt")]
if __name__ == "__main__": open("s16.plan", "w").write(f"""# day 16: guns round the north furnaces (from the checkpoint at 12h41, before the raid that broke them), then steel from electric furnaces
from s15m
{standing()}[ """ + "\n  ".join(f"gt{i}: paste gun-turret @{c} N" for i, c in enumerate(G)) + """
  at +90s
  """ + "\n  ".join(f"carry firearm-magazine 20 in @{c} --name gun-turret" for c in G + ["62,-51", "62,-48", "66,-52", "66,-48", "42,-150"]) + f"""
]
[ {hop('b2', 'electric-furnace', steel_plate=20, advanced_circuit=10, stone_brick=20).strip()}
  {B('b2', 'electric-furnace', 10)}
  when {held('s16', 's15')}
  warn "the parts are there"
{open('out/s16.decon').read()}
  at +110s
  paste out/s16a.fkp @0,0 ghosts force
  at +5m
  {LIM.strip()}
  {SHELF.strip()}
  {track('b2', PROG['b2'])[1:].strip()[:-1].strip()}
]
{LIM}{SHELF}{programme(only=('b1','b3','b4','b5'), skip=('cargo-landing-pad','rocket-silo','space-platform-starter-pack','solar-panel','electric-furnace'))}
[ at +60m
  save s16a
  at +120m
  save s16x ]
end +180m
""")
