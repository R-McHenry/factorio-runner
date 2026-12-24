"""Stage 3: the copper row, the mall (M1, M2), red and green packs, four labs."""
from gen import *
from s02 import unit
A1="assembling-machine-1"
if __name__=="__main__":
    l=L("port3"); l.add("roboport",-20,30)
    for x in (-1,-9): l.pole(x,28)
    l.pole(-17,28); l.save()
    l=L("copper1")
    for x in (-40,-43,-46): unit(l,x,28)
    # coal goes on from the end of the iron row, north along x=-38, and west over the furnaces' hands
    for x in (-37,): l.add("transport-belt",x,79,"W")
    l.belt((-38,79),(-38,34)); l.belt((-38,33),(-48,33))
    l.belt((-47,34),(-40,34)); l.add("underground-belt",-39,34,"E",ug="in"); l.add("underground-belt",-37,34,"E",ug="out"); l.belt((-36,34),(-31,34))
    l.hand(-31,35,"N",kind="fast-inserter"); l.add("storage-chest",-31,36); l.hand(-32,35,"N"); l.add("storage-chest",-32,36)
    for x,y in ((-24,33),(-29,36),(-36,31),(-39,31),(-45,31)): l.pole(x,y)
    l.save()
    l=L("m1w"); wheel(l,18,28,None,{"W":(A1,"iron-gear-wheel")},give=["WS"],out={"Wb":("iron-gear-wheel",100)}); l.save()
    l=L("m2"); wheel(l,28,28,{"iron-plate":60,"iron-gear-wheel":30,"electronic-circuit":30},
        {"N":(A1,"inserter"),"E":(A1,"transport-belt"),"S":(A1,A1),"W":(A1,"long-handed-inserter")},
        out={"Nb":("inserter",50),"Wb":("long-handed-inserter",20),"Ea":("transport-belt",200),"Sa":(A1,8)}); l.save()
    l=L("red"); wheel(l,28,18,{"iron-plate":40,"copper-plate":20},
        {"N":(A1,"iron-gear-wheel"),"E":(A1,"automation-science-pack")},give=["NE"],
        out={"Ea":("automation-science-pack",100)},chest="passive-provider-chest"); l.save()
    l=L("green"); wheel(l,38,28,{"iron-plate":60,"electronic-circuit":20},
        {"N":(A1,"iron-gear-wheel"),"E":(A1,"transport-belt"),"W":(A1,"inserter"),"S":(A1,"logistic-science-pack")},
        give=["NE","NW","ES","WS"],out={"Sa":("logistic-science-pack",100)},chest="passive-provider-chest"); l.save()
    l=L("labs"); wheel(l,28,8,{"automation-science-pack":12,"logistic-science-pack":12},{a:("lab",None) for a in "ESWN"}); l.save()
    plan("s03",'''# Stage 3: machines for the mall, then copper, packs and labs.
from s02
[
  {{A('iron-gear-wheel')}}
  request @18,28 requester-chest copper-plate=40 iron-plate=60
  when have iron-gear-wheel >= 45
  {{A('assembling-machine-1')}}
  research automation logistic-science-pack steel-processing automation-2
  request @18,28 requester-chest copper-plate=40 iron-plate=60 iron-gear-wheel=20 electronic-circuit=20
  p: paste out/port3.fkp @0,0 ghosts force
  when have assembling-machine-1 >= 1
  w: paste out/m1w.fkp @0,0 ghosts
  when built p
  c: paste out/copper1.fkp @0,0 ghosts force
  when have assembling-machine-1 >= 4
  m: paste out/m2.fkp @0,0 ghosts
  when built m
  {{A('electric-mining-drill')}}
  r: paste out/red.fkp @0,0 ghosts
  g: paste out/green.fkp @0,0 ghosts
  when built r and built g and built c
  save s03a
  request @18,28 requester-chest copper-plate=40 iron-plate=60 iron-gear-wheel=20 electronic-circuit=20 transport-belt=8
  {{A('lab')}}
  paste out/labs.fkp @0,0 ghosts
  when made logistic-science-pack >= 5
  save s03
]
end +60m
''',A=lambda r:swap(18,28,"S",A1,r))
