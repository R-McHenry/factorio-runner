"""Stage 2: a lab, the first forty red packs, electric drills, then the two smelting mines (iron, copper) and coal."""
from gen import *
def unit(l,x,D,south=False,furnace="stone-furnace"):
    """a drill dropping into a furnace; coal in from y=D+5, plates out onto y=D+6 (north row) / the same belts from the south row"""
    if not south:
        l.add("electric-mining-drill",x,D,"S"); l.add(furnace,x,D+3)
        l.hand(x-1,D+4,"S"); l.hand(x,D+4,"N",kind="long-handed-inserter")
    else:
        l.add("electric-mining-drill",x,D+11,"N"); l.add(furnace,x,D+9)
        l.hand(x-1,D+7,"N",kind="long-handed-inserter"); l.hand(x,D+7,"S")
def row(name,xs,D,poles=True,south=False,furnace="stone-furnace"):
    l=L(name)
    for x in xs: unit(l,x,D,south,furnace)
    if poles:
        for x in xs[::2]: l.pole(x+1,D+(8 if south else 3))
    return l
if __name__=="__main__":
    l=L("wL"); wheel(l,28,8,{"automation-science-pack":10},{"W":("lab",None)}); l.save()
    l=L("port2"); l.add("roboport",18,48); l.pole(15,34);l.pole(15,42);l.pole(15,50); l.save()
    # coal: two drills on the belt x=38, west along y=57, down x=2, west along y=79 under the iron row
    l=L("coal"); l.add("electric-mining-drill",36,53,"E"); l.add("electric-mining-drill",40,53,"W")
    l.belt((38,52),(38,56)); l.belt((38,57),(3,57)); l.belt((2,57),(2,78)); l.belt((2,79),(-36,79))
    for x in (38,31,23,16,9): l.pole(x,58 if x!=38 else 51)
    l.pole(34,56); l.save()
    l=row("iron1",[-5,-8,-11,-14,-17,-20],74)
    l.belt((-21,80),(0,80)); l.belt((1,80),(1,72)) ; l.belt((1,71),(1,69))
    l.pole(4,71);l.pole(4,64);l.pole(4,57);l.pole(3,79);l.pole(-19,77);l.pole(-2,68)
    l.hand(0,70,"E"); l.hand(0,69,"E",kind="fast-inserter"); l.add("storage-chest",-1,70); l.add("storage-chest",-1,69)
    l.save()
    plan("s02",'''# Stage 2: a lab, forty red packs, electric drills; the coal mine and the iron row.
from s01
[
  {{A('iron-gear-wheel')}}
  when have electronic-circuit >= 50 and have iron-gear-wheel >= 14
  request @18,28 requester-chest copper-plate=40 iron-plate=60 iron-gear-wheel=20 electronic-circuit=20 transport-belt=8
  {{A('lab')}}
  when have lab >= 1
  paste out/wL.fkp @0,0 ghosts
  {{A('iron-gear-wheel')}}
  request @18,28 requester-chest copper-plate=40 iron-plate=60
  when have iron-gear-wheel >= 40
  request @18,28 requester-chest copper-plate=40 iron-plate=20 iron-gear-wheel=20
  {{A('automation-science-pack')}}
  research electric-mining-drill automation
  when research electric-mining-drill and research automation
  {{A('iron-gear-wheel')}}
  request @18,28 requester-chest copper-plate=40 iron-plate=60
  when have iron-gear-wheel >= 50
  request @18,28 requester-chest copper-plate=40 iron-plate=60 iron-gear-wheel=20 electronic-circuit=10
  {{A('electric-mining-drill')}}
  save s02a
  o: paste out/port2.fkp @0,0 ghosts force
  when built o
  c: paste out/coal.fkp @0,0 ghosts force
  i: paste out/iron1.fkp @0,0 ghosts force
  when built c and built i
  when made iron-plate >= 900
  save s02
]
end +30m
''',A=lambda r:swap(18,28,"S","assembling-machine-1",r))
