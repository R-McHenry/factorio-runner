"""Stage 4: steel, stone, more iron and copper, ten labs, twice the packs, assembling-machine-2."""
from gen import *
from s02 import row
from s03 import A1
A2="assembling-machine-2"
if __name__=="__main__":
    l=row("iron2",[-23,-26,-29,-32,-35],74)
    l.pole(-37,77)
    l.belt((-36,80),(-22,80)); l.save()
    l=row("copper2",[-49,-52,-55],28)
    l.belt((-49,33),(-56,33)); l.belt((-56,34),(-48,34)); l.save()
    # furnace wheel: three on steel, one on brick
    l=L("steel"); wheel(l,8,28,{"iron-plate":80,"coal":20,"stone":20},{a:("stone-furnace",None) for a in "ESWN"},
        out={"Ea":("steel-plate",200),"Sa":("steel-plate",200),"Wb":("stone-brick",100),"Nb":("steel-plate",200)},
        only={"E":["iron-plate","coal"],"S":["iron-plate","coal"],"N":["iron-plate","coal"],"W":["stone","coal"]}); l.save()
    l=L("stone"); l.add("roboport",50,-8)
    for x,y in ((35,5),(42,1),(47,-4),(55,-7)): l.pole(x,y)
    l.add("electric-mining-drill",59,-8,"N"); l.add("passive-provider-chest",59,-10); l.pole(57,-10)
    l.add("electric-mining-drill",41,60,"W"); l.add("passive-provider-chest",39,60); l.pole(39,58)
    l.save()
    l=L("labs2")
    for (x,y),(hx,hy),d in (((35,7),(33,7),"W"),((39,7),(37,7),"W"),((27,1),(27,3),"S"),((27,-3),(27,-1),"S"),((21,9),(23,9),"E"),((17,9),(19,9),"E")):
        l.add("lab",x,y); l.hand(hx,hy,d)
    l.pole(33,5); l.pole(37,5); l.pole(25,3); l.pole(25,-1); l.pole(23,7); l.pole(19,7); l.save()
    l=L("red2"); wheel(l,28,18,{"iron-plate":40,"copper-plate":20,"transport-belt":10,"inserter":10},
        {"N":(A1,"iron-gear-wheel"),"E":(A1,"automation-science-pack"),"W":(A1,"automation-science-pack"),"S":(A1,"logistic-science-pack")},give=["NE","NW"],
        out={"Ea":("automation-science-pack",100),"Wb":("automation-science-pack",100),"Sa":("logistic-science-pack",100)},chest="passive-provider-chest"); l.save()
    plan("s04",'''# Stage 4: steel and stone, more plates, ten labs, twice the packs.
from s03
on keep repeat 1m when alert no-research do research automation-2 logistics engine fluid-handling oil-gathering circuit-network advanced-material-processing
[
  {{A('iron-gear-wheel')}}
  a: paste out/iron2.fkp @0,0 ghosts force
  b: paste out/copper2.fkp @0,0 ghosts force
  c: paste out/labs2.fkp @0,0 ghosts force
  d: paste out/red2.fkp @0,0 ghosts force
  e: paste out/stone.fkp @0,0 ghosts force
  decon 5,25,11,26
  decon 5,27,6,27
  decon 8,27,11,27
  decon 5,28,11,28
  decon 5,29,8,29
  decon 10,29,11,29
  decon 5,30,11,31
  at +30s
  f: paste out/steel.fkp @0,0 ghosts force
  when built a and built b and built c and built d and built e and built f
  save s04a
  when made steel-plate >= 60 and research automation-2
  request @18,28 requester-chest copper-plate=40 iron-plate=60 iron-gear-wheel=20 electronic-circuit=20 steel-plate=20 assembling-machine-1=4
  {{A('assembling-machine-2')}}
  when have assembling-machine-2 >= 6
  upgrade @31,17 assembling-machine-1 assembling-machine-2
  upgrade @25,19 assembling-machine-1 assembling-machine-2
  upgrade @29,21 assembling-machine-1 assembling-machine-2
  upgrade @39,31 assembling-machine-1 assembling-machine-2
  upgrade @19,31 assembling-machine-1 assembling-machine-2
  when research oil-gathering
  save s04
  stop
]
end +100m
''',A=lambda r:swap(18,28,"S",A1,r))
