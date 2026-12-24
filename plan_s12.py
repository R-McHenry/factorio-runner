from prog import *
from stock import held
if __name__ == "__main__": open("s12.plan", "w").write(f"""# day 12: a mine far in the east; its plates go into the old strands
from silo
{standing()}{LIM}{limits(a=(17,-69,"processing-unit",60))}[ # four hundred steel lay on a belt that nobody drew from, and the benches had none
{open('out/steelgrab.decon').read()}
  at +60s
  {hop('b2', 'roboport', steel_plate=45, iron_gear_wheel=45, advanced_circuit=45).strip()}
  {B('b2', 'roboport', 6)}
  when have roboport >= 5
  paste out/s12port.fkp @0,0 ghosts force
  warn "ports go out"
  {track('b2', PROG['b2'])[1:].strip()[:-1].strip()}
]
[ when {held('s12', 's11')}
  warn "the parts are there"
{open('out/s12.decon').read()}
  at +110s
  paste out/s12a.fkp @0,0 ghosts force
  at +15m
  {LIM.strip()}
  {SHELF.strip()}
  save s12a
]
{programme(only=('b1','b3','b4'), skip=('cargo-landing-pad','rocket-silo'))}
[ {hop('b5', 'small-electric-pole', wood=40, copper_cable=40).strip()}
  {B('b5', 'small-electric-pole', 260)}
  when have small-electric-pole >= 160
  {track('b5', PROG['b5'])[1:].strip()}
{STATION}[ at +239m
  save s12x ]
end +240m
""")
