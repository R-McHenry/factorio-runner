"""Stage 7d: the nests round the west mine are are cleared in s07c by turrets set ever nearer (robots build and load them); here the mine gets a thicker guard.
The first guard of 20 turrets (s07c) stood about three hours, then 125 biters with mediums among them ate it and the mine."""
from gen import *
def clump(n,pts):
    l=L(n)
    for x,y in pts: l.add("gun-turret",x,y,"N")
    l.raw()
if __name__=="__main__":
    clump("guard2",[(x,y) for y in (199,235) for x in range(-417,-380,6)]+[(-423,y) for y in range(202,234,6)]+[(-376,y) for y in range(202,234,6)])
    plan("s07d",'''# Stage 7d: a thicker guard and a rest.
from s07c
on keep repeat 1m when alert no-research do research physical-projectile-damage-2 weapon-shooting-speed-2 military-2 worker-robots-speed-2 rocket-silo electric-energy-accumulators solar-energy modules quality-module efficiency-module stone-wall research-speed-1 research-speed-2 advanced-material-processing-2
on hand repeat 5m when free fast-inserter >= 1 do paste fast-inserter @18,29 N ghosts
on acid repeat 20m when free sulfur >= 200 do carry sulfur 200 in @42,-28
on acid2 repeat 3h when free iron-plate >= 200 do carry iron-plate 200 in @42,-29
on arm repeat 1m when free firearm-magazine >= 1 do game --file lua/arm.lua n=20 low=10
[
  {{mk('gun-turret',26,hand='fast-inserter')}}
  g: paste out/guard2.fkp @0,0 ghosts force
  when built g
  at +30m
  game --file lua/net.lua
  save s07d
  stop
]
end +600m
''')
