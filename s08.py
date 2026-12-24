"""Stage 8: the silo, a small station that makes white packs beside its hub, the landing pad."""
from gen import *
from s04 import A2
P="passive-provider-chest"
if __name__=="__main__":
    l=L("silo"); l.add("rocket-silo",50,12,"N",recipe="rocket-part")
    for y in (10,12,14): l.hand(45,y,"W"); l.add("steel-chest",44,y)
    l.pole(45,8); l.pole(45,11); l.save()
    l=L("pad"); l.add("cargo-landing-pad",20,2,"N"); l.save()
    l=L("caps"); l.hand(24,-12,"S",limit=("low-density-structure",400)); l.hand(35,-29,"W",limit=("rocket-fuel",300)); l.hand(39,-15,"W",limit=("processing-unit",400)); l.raw()
    s=Ship("station")
    # hub cells -4..3. North side: two crushers; south side: the pack makers; east and west: collectors, panels
    s.hub(-2,-5,"S",only=["carbonic-asteroid-chunk"],when=("carbon","<",100)); s.add("crusher",-1,-7,"N",recipe="carbonic-asteroid-crushing"); s.hub(-1,-5,"N")
    s.hub(1,-5,"S",only=["oxide-asteroid-chunk"],when=("ice","<",100)); s.add("crusher",2,-7,"N",recipe="oxide-asteroid-crushing"); s.hub(2,-5,"N")
    for x in (-3,1):
        s.hub(x-1,4,"N",when=("space-science-pack","<",1500)); s.add(A2,x,6,recipe="space-science-pack"); s.hub(x,4,"S")
    CK=["carbonic-asteroid-chunk","oxide-asteroid-chunk"]; s.collector(6,-1,"E",CK)
    s.hub(4,-1,"E",only=["carbonic-asteroid-chunk"],when=("carbonic-asteroid-chunk","<",5)); s.hub(4,0,"E",only=["oxide-asteroid-chunk"],when=("oxide-asteroid-chunk","<",5))
    s.collector(-7,-1,"W",CK)
    s.hub(-5,-1,"W",only=["carbonic-asteroid-chunk"],when=("carbonic-asteroid-chunk","<",5)); s.hub(-5,0,"W",only=["oxide-asteroid-chunk"],when=("oxide-asteroid-chunk","<",5))
    for x,y in ((5,-6),(-4,-7),(5,6),(-6,6)): s.add("solar-panel",x,y)
    for p in ((0,-5),(4,-4),(-5,-4),(4,4),(-1,4),(-5,4),(4,1),(-5,1)): s.pole(*p)
    s.save()
    # the attack of 25h10 came from the nests at (120,0): the east and north side had no turrets
    l=L("homeguard3")
    for x,y,n in ((92,-2,3),(92,-21,3),(92,-36,3),(99,38,2),(84,-46,2),(46,-60,2),(0,-56,2),(62,-12,2)):
        for i in range(n):
            for j in range(2): l.add("gun-turret",x+3*i,y+3*j,"N")
    l.raw()
    l=L("homeguard4")      # the field in the south-west and the iron mine in the east
    for x,y,n in ((-34,90,3),(-14,90,3),(6,84,2)):
        for i in range(n):
            for j in range(2): l.add("gun-turret",x+3*i,y+3*j,"N")
    l.raw()
    l=L("homeguard5")
    for x,y,n in ((276,-75,3),(300,-73,2),(280,-42,3),(309,-58,3),(250,-76,2)):
        for i in range(n):
            for j in range(2): l.add("gun-turret",x+3*i,y+3*j,"N")
    l.raw()
    l=L("depoteast")      # home's builders flew past the nests at (150,0) to the iron mine and died: the east gets a network of its own, goods cross on a belt
    l.add("steel-chest",136,-63); l.hand(137,-63,"W"); l.belt((138,-63),(202,-63)); l.hand(202,-64,"S"); l.hand(203,-63,"W",only=["firearm-magazine","gun-turret","transport-belt","electric-mining-drill","medium-electric-pole"]); l.add("storage-chest",204,-63)
    l.pole(137,-64); l.save()
    l=L("rounds3"); l.hand(24,27,"S",limit=("firearm-magazine",2500)); l.hand(27,28,"E",kind="fast-inserter"); l.raw()      # the pipe maker of wheel m2 makes rounds from here on
    plan("s08",'''# Stage 8: rounds and turrets first, the east cut off with a depot of its own; then the silo, the first platform and white packs.
from s07f
on keep repeat 10m when alert no-research do research worker-robots-speed-2 rocket-silo electric-energy-accumulators solar-energy modules quality-module research-speed-1 research-speed-2 advanced-material-processing-2 efficiency-module stone-wall military-science-pack productivity-module logistics-2 utility-science-pack research-speed-3 speed-module mining-productivity-1 landfill laser
on arm repeat 10m when have firearm-magazine >= 20 do game --file lua/fort2.lua n=80 low=15
on hand repeat 10m when free fast-inserter >= 1 do paste fast-inserter @18,29 N ghosts
on west repeat 2h when free firearm-magazine >= 300 do carry firearm-magazine 200 in @-105,139 --name steel-chest
on west2 repeat 4h when free gun-turret >= 6 do carry gun-turret 5 in @-105,139 --name steel-chest
on west3 repeat 4h when free construction-robot >= 6 do carry construction-robot 5 in @-105,139 --name steel-chest
on acid repeat 20m when free sulfur >= 200 do carry sulfur 200 in @42,-28
on acid2 repeat 3h when free iron-plate >= 200 do carry iron-plate 200 in @42,-29
[ when used space-platform-starter-pack >= 1
  on l1 repeat 5m when free low-density-structure >= 50 do carry low-density-structure 50 in @44,10
]
[ when used space-platform-starter-pack >= 1
  on l2 repeat 5m when free processing-unit >= 50 do carry processing-unit 50 in @44,12
]
[ when used space-platform-starter-pack >= 1
  on l3 repeat 5m when free rocket-fuel >= 50 do carry rocket-fuel 50 in @44,14
]
[ when used space-platform-starter-pack >= 1
  on hw repeat 3m when stands rocket-silo >= 1 do game --file lua/hubwire.lua
]
[ when used space-platform-starter-pack >= 1
  on hw2 repeat 5m when stands rocket-silo >= 1 do game --file lua/toss.lua keep=6
]
[ when done dpe
  on e1 repeat 30m when free firearm-magazine >= 300 do carry firearm-magazine 200 in @136,-63 --name steel-chest
]
[ when done dpe
  on e2 repeat 4h when free gun-turret >= 6 do carry gun-turret 4 in @136,-63 --name steel-chest
]
[ when done dpe
  on e3 repeat 4h when free construction-robot >= 6 do carry construction-robot 4 in @136,-63 --name steel-chest
]
[
  paste out/caps.fkp @0,0 ghosts
  decon 27,28,27,28
  recipe @25,29 assembling-machine-1 firearm-magazine
  at +20s
  paste out/rounds3.fkp @0,0 ghosts force
  {{mk('assembling-machine-2',5,hand='fast-inserter')}}
  upgrade @25,29 assembling-machine-1 assembling-machine-2
  at +1m
  paste out/rounds3.fkp @0,0 ghosts force
  {{mk('storage-chest',1,hand='fast-inserter')}}
  {{mk('steel-chest',2,hand='fast-inserter')}}
  {{mk('medium-electric-pole',3,hand='fast-inserter',copper_cable=40)}}
  dpe: paste out/depoteast.fkp @0,0 ghosts force
  when built dpe
  decon 152,-68,155,-65
  {{mk('gun-turret',40,hand='fast-inserter')}}
  paste out/homeguard3.fkp @0,0 ghosts force
  {{mk('gun-turret',42,hand='fast-inserter')}}
  carry gun-turret 26 in @136,-63 --name steel-chest
  paste out/homeguard4.fkp @0,0 ghosts force
  paste out/homeguard5.fkp @0,0 ghosts force
  {{mk('construction-robot',20,hand='fast-inserter')}}
  carry construction-robot 20 in @136,-63 --name steel-chest
  {{mk('logistic-robot',25)}}
  carry logistic-robot 25 in @8,8
  at +1m
  {{mk('logistic-robot',25)}}
  carry logistic-robot 25 in @18,48
  {{mk('construction-robot',20,hand='fast-inserter')}}
  carry construction-robot 20 in @54,-36 --name steel-chest
  save s08g
  when research rocket-silo
  {{mk('rocket-silo',1,hand='fast-inserter')}}
  a: paste out/silo.fkp @0,0 ghosts force
  {{mk('space-platform-foundation',130,hand='fast-inserter')}}
  {{mk('space-platform-starter-pack',1,hand='fast-inserter')}}
  carry stone-brick 200 in @44,-27
  carry iron-ore 40 in @45,-27
  {{mk('cargo-landing-pad',1)}}
  {{mk('steel-chest',6,hand='fast-inserter').replace('when have steel-chest >= 6','at +3m')}}
  when built a
  p: paste out/pad.fkp @0,0 ghosts force
  save s08a
  game --file lua/autosilo.lua
  game --file platform.lua create name=station
  carry low-density-structure 50 in @44,10
  carry processing-unit 50 in @44,12
  carry rocket-fuel 50 in @44,14
  {{mk('space-platform-foundation',90,hand='fast-inserter')}}
  {{mk('assembling-machine-2',4,hand='fast-inserter')}}
  {{mk('medium-electric-pole',12,hand='fast-inserter',copper_cable=40)}}
  when used space-platform-starter-pack >= 1
  save s08b
  when research space-platform
  {{mk('asteroid-collector',2)}}
  {{mk('crusher',2)}}
  decon 8,14,11,16
  decon 8,18,16,20
  paste out/station.fkp @0,0 ghosts on platform-1
  {{coll}}
  game --file lua/cargo.lua on=station list=1 from=nauvis iron-plate=1000:500
  game --file lua/cargo.lua pad=nauvis list=1 space-science-pack=1000
  request @28,8 requester-chest automation-science-pack=12 logistic-science-pack=12 chemical-science-pack=12 space-science-pack=12
  when made space-science-pack >= 5
  save s08
  stop
]
end +600m
''',coll=s.coll_line("station"))
