from prog import *
from stock import held
if __name__ == "__main__": open("s13.plan", "w").write(f"""# day 13: copper from the north
from s12x
{standing()}{LIM}{limits(a=(17,-69,'processing-unit',60))}[ {hop('b2', 'roboport', steel_plate=45, iron_gear_wheel=45, advanced_circuit=45).strip()}
  {B('b2', 'roboport', 6)}
  when have roboport >= 3
  paste out/s13port.fkp @0,0 ghosts force
  warn "ports go out"
  {track('b2', PROG['b2'])[1:].strip()[:-1].strip()}
]
[ when {held('s13', 's12')}
  warn "the parts are there"
{open('out/s13.decon').read()}
  at +150s
  paste out/s13a.fkp @0,0 ghosts force
  at +15m
  {LIM.strip()}
  {SHELF.strip()}
  save s13a
]
{programme(only=('b1','b3','b4','b5'), skip=('cargo-landing-pad','rocket-silo','space-platform-starter-pack','solar-panel','electric-furnace'))}
{STATION.replace('game --file platform.lua create name=tangle', '# asked for already') if True else ''}[ at +239m
  save s13x ]
end +240m
""")
