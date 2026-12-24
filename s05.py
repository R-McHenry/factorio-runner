"""Stage 5: oil, plastic, sulfur, red circuits, blue packs."""
from gen import *
from s03 import A1
from s04 import A2
if __name__=="__main__":
    l=L("wells")
    for x in (6,11,16): l.add("pumpjack",x,-10,"N")
    pipes(l,(7,-12),(18,-12))
    for p in ((8,-4),(8,-9),(13,-9),(13,-17)): l.pole(*p)
    l.save()
    l=L("refine")
    for x in (9,17): l.add("oil-refinery",x,-17,"N",recipe="basic-oil-processing")
    pipes(l,(10,-14),(10,-13)); pipes(l,(18,-14),(18,-13))
    # water, from the plant's line at x=-8
    pipes(l,(-7,-14),(8,-14)); under(l,(9,-14),(15,-14)); pipes(l,(16,-14),(16,-14)); under(l,(17,-14),(20,-14))
    pipes(l,(21,-14),(21,-18)); under(l,(22,-18),(24,-18)); pipes(l,(25,-18),(25,-23),(27,-23))
    # gas
    pipes(l,(11,-20),(11,-21),(23,-21)); pipes(l,(19,-20),(19,-21)); pipes(l,(23,-21),(23,-16),(28,-16)); pipes(l,(23,-21),(23,-25),(29,-25),(29,-23))
    l.add("chemical-plant",28,-21,"N",recipe="sulfur"); l.hand(28,-19,"N",limit=("sulfur",200)); l.add("passive-provider-chest",28,-18)
    l.pole(20,-12); l.pole(26,-19); l.pole(24,-14)
    l.save()
    l=L("c1"); wheel(l,28,-11,{"coal":20,"copper-plate":40,"electronic-circuit":40},
        {"N":("chemical-plant","plastic-bar"),"E":(A2,"advanced-circuit"),"W":(A2,"advanced-circuit"),"S":(A2,"copper-cable")},
        give=["NE","NW","SE","SW"],out={"Ea":("advanced-circuit",200),"Wb":("advanced-circuit",200)},chest="passive-provider-chest"); l.save()
    for n,cx in (("b1",28),("b2",38)):
        l=L(n); wheel(l,cx,38,{"iron-plate":20,"steel-plate":20,"iron-gear-wheel":20,"advanced-circuit":12,"sulfur":8},
            {"N":(A2,"pipe"),"E":(A2,"engine-unit"),"W":(A2,"engine-unit"),"S":(A2,"chemical-science-pack")},
            give=["NE","NW","ES","WS"],out={"Sa":("chemical-science-pack",100)},chest="passive-provider-chest"); l.save()
    plan("s05",'''# Stage 5: oil, plastic, sulfur, red circuits and blue packs.
from s04
on keep repeat 1m when research oil-processing and alert no-research do research plastics sulfur-processing advanced-circuit chemical-science-pack battery flammables concrete
on keep2 repeat 1m when alert no-research and research concrete do research research-speed-1 modules quality-module
[
  upgrade @21,27 assembling-machine-1 assembling-machine-2
  upgrade @17,25 assembling-machine-1 assembling-machine-2
  recipe @25,29 assembling-machine-1 pipe
  {{mk('pumpjack',3,steel_plate=20,pipe=20)}}
  w: paste out/wells.fkp @0,0 ghosts force
  {{mk('pipe-to-ground',10,pipe=40)}}
  when research oil-processing
  {{mk('oil-refinery',2,steel_plate=30,pipe=20,stone_brick=20)}}
  {{mk('chemical-plant',6,steel_plate=20,pipe=20)}}
  r: paste out/refine.fkp @0,0 ghosts force
  when research advanced-circuit
  c: paste out/c1.fkp @0,0 ghosts force
  b: paste out/b1.fkp @0,0 ghosts force
  d: paste out/b2.fkp @0,0 ghosts force
  request @28,8 requester-chest automation-science-pack=12 logistic-science-pack=12 chemical-science-pack=12
  when built w and built r and built c and built b and built d
  save s05a
  when made chemical-science-pack >= 6
  save s05
]
end +200m
''')
