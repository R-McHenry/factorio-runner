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
    l=L("depot")      # the west gets a network and builders of its own (home's flew over nests and died, eighty of them): goods cross by a short belt
    l.add("steel-chest",-105,139); l.hand(-105,140,"N"); l.belt((-105,141),(-105,164)); l.add("transport-belt",-105,165,"W"); l.add("transport-belt",-106,165,"W")
    l.add("roboport",-109,166); l.hand(-107,165,"E"); l.hand(-106,166,"N",only=["firearm-magazine","gun-turret"]); l.add("storage-chest",-106,167)
    l.pole(-104,140); l.pole(-107,163); l.save()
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
  {{mk('roboport',1,hand='fast-inserter')}}
  {{mk('gun-turret',21,hand='fast-inserter')}}
  {{mk('storage-chest',1,hand='fast-inserter')}}
  {{mk('steel-chest',2,hand='fast-inserter')}}
  {{mk('iron-stick',8,hand='fast-inserter')}}
  {{mk('medium-electric-pole',2,hand='fast-inserter',copper_cable=40)}}
  dp: paste out/depot.fkp @0,0 ghosts force
  when built h1 and built h2 and built dp
  {{mk('construction-robot',20,hand='fast-inserter')}}
  carry construction-robot 15 in @-105,139 --name steel-chest
  at +10m
  decon -111,134,-108,137
  carry firearm-magazine 400 in @-105,139 --name steel-chest
  carry gun-turret 10 in @-105,139 --name steel-chest
  {{mk('firearm-magazine',903,hand='fast-inserter')}}
  at +10m
  save s07f
  stop
]
end +60h
''')
