"""Stage 7f: turrets round home and along the copper belt, after biters ate a third of the home base at 18 h.
The spidertron hunting nests with its own turrets (lua/hunt.lua) was tried first: five nests taken in one try, the spidertron lost in three others."""
from gen import *
if __name__=="__main__":
    for nm,pts in (("homeguard1",((-78,-8),(-80,28),(-78,60),(-15,62),(20,72),(52,70),(72,62),(98,60))),("homeguard2",((-50,72),(-16,-41),(20,-60),(75,-50),(-125,60),(-125,120),(-95,150)))):
        l=L(nm)
        for x,y in pts:
            for a in (-2,1):
                for b in (-2,1): l.add("gun-turret",x+a,y+b,"N")
        l.raw()
    l=L("robotin"); l.add("steel-chest",54,-36); l.hand(55,-36,"W"); l.raw()      # new builders go through this chest into the port beside it
    plan("s07f",'''# Stage 7f: turrets round home.
from s07e
on arm repeat 10m when free firearm-magazine >= 1 do game --file lua/fort.lua n=80 low=15
on keep repeat 10m when alert no-research do research construction-robotics repair-pack quality-module rocket-silo electric-energy-accumulators solar-energy research-speed-1 research-speed-2 advanced-material-processing-2 modules
on hand repeat 10m when free fast-inserter >= 1 do paste fast-inserter @18,29 N ghosts
on acid repeat 20m when free sulfur >= 200 do carry sulfur 200 in @42,-28
on acid2 repeat 3h when free iron-plate >= 200 do carry iron-plate 200 in @42,-29
on arm2 repeat 10m when done h1 do game --file lua/fort.lua n=80 low=15
[
  research repair-pack construction-robotics
  {{mk('gun-turret',32,hand='fast-inserter')}}
  h1: paste out/homeguard1.fkp @0,0 ghosts force
  {{mk('gun-turret',33,hand='fast-inserter')}}
  h2: paste out/homeguard2.fkp @0,0 ghosts force
  when research construction-robotics
  {{mk('construction-robot',20,hand='fast-inserter')}}
  paste out/robotin.fkp @0,0 ghosts
  at +2m
  carry construction-robot 20 in @54,-36 --name steel-chest
  {{mk('firearm-magazine',900,hand='fast-inserter')}}
  {{mk('firearm-magazine',901,hand='fast-inserter')}}
  {{mk('firearm-magazine',902,hand='fast-inserter')}}
  when built h1 and built h2
  at +10m
  save s07f
  stop
]
end +60h
''')
