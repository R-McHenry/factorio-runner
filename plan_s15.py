import grow; grow.gone('s15', 's12')      # everything the three days take up at once
from prog import *
from stock import held
if __name__ == "__main__": open("s15.plan", "w").write(f"""# days 13, 14 and 15 in one: copper from the north; batteries, robots, rocket fuel; the dead rows' coal goes east
from s12x
{standing()}{open('coal_by_hand.txt').read()}{LIM}on bat1 repeat 3m when time >= 10h do carry iron-plate 20 in @-10,-73 --name chemical-plant
on bat2 repeat 3m when time >= 10h do carry copper-plate 20 in @-10,-73 --name chemical-plant
on bat3 repeat 3m when time >= 10h do carry battery 20 out @-10,-73 --name chemical-plant
[ {hop('b2', 'roboport', steel_plate=45, iron_gear_wheel=45, advanced_circuit=45).strip()}
  {B('b2', 'roboport', 6)}
  when have roboport >= 3
  paste out/s13port.fkp @0,0 ghosts force
  warn "ports go out"
  {track('b2', PROG['b2'])[1:].strip()[:-1].strip()}
]
[ when {held('s15', 's12')}
  warn "the parts are there"
  decon 106,25,106,25
  decon -38,54,-38,54
{open('out/s15.decon').read()}
  at +110s
  paste out/s15a.fkp @0,0 ghosts force
  at +10m
  {LIM.strip()}
  {SHELF.strip()}
  save s15a
]
{programme(only=('b1','b3','b4','b5'), skip=('cargo-landing-pad','rocket-silo','space-platform-starter-pack','solar-panel','electric-furnace'))}
{STATION.replace('game --file platform.lua create name=tangle', '# asked for already')}[ at +239m
  save s15x ]
end +240m
""")
