"""Stage 7: advanced oil, lubricant, acid, rocket fuel, processing units, electric engines, robot frames, low density structure, concrete,
a circuit block on the plate belts, and steam tanks that keep the reactor's heat."""
from gen import *
from s04 import A2
from s02 import row
P="passive-provider-chest"; F="fast-inserter"; LG="long-handed-inserter"; CH="chemical-plant"
if __name__=="__main__":
    l=L("steam")
    for x,y in ((-13,5),(-11,8),(-9,5),(-7,8)): l.add("storage-tank",x,y,"N")
    l.save()
    l=L("oil2")
    # heavy
    pipes(l,(7,-20),(7,-30)); under(l,(7,-31),(7,-33)); pipes(l,(7,-34),(7,-36),(26,-36)); pipes(l,(7,-23),(15,-23)); under(l,(15,-20),(15,-22))
    # light
    under(l,(9,-20),(9,-24)); pipes(l,(9,-25),(17,-25)); under(l,(17,-20),(17,-24)); pipes(l,(9,-25),(9,-30)); under(l,(9,-31),(9,-33)); pipes(l,(9,-34),(33,-34))
    # water
    pipes(l,(-7,-32),(6,-32)); pipes(l,(7,-32),(45,-32))
    for x in (12,16,20,38): pipes(l,(x,-31),(x,-31))
    l.add(CH,13,-29,"N",recipe="heavy-oil-cracking"); under(l,(14,-31),(14,-35)); pipes(l,(12,-27),(12,-25))
    for x in (17,21): l.add(CH,x,-29,"N",recipe="light-oil-cracking"); under(l,(x+1,-31),(x+1,-33))
    pipes(l,(16,-27),(23,-27),(23,-26))
    l.add(CH,25,-29,"N",recipe="lubricant"); under(l,(26,-31),(26,-35)); pipes(l,(26,-27),(34,-27),(34,-12),(35,-12))
    l.add(CH,29,-29,"N",recipe="solid-fuel-from-light-oil"); under(l,(30,-31),(30,-33)); l.hand(31,-29,"W",kind=F)
    l.add(A2,33,-29,"N",recipe="rocket-fuel"); under(l,(33,-31),(33,-33)); l.hand(35,-29,"W",limit=("rocket-fuel",120)); l.add(P,36,-29)
    # acid
    l.add(CH,39,-29,"N",recipe="sulfuric-acid"); l.hand(41,-29,"E"); l.hand(41,-28,"E"); l.add("steel-chest",42,-29); l.add("steel-chest",42,-28)
    pipes(l,(38,-27),(38,-17)); pipes(l,(38,-17),(37,-17),(37,-16)); pipes(l,(38,-17),(42,-17),(42,-14))
    # concrete
    l.add(A2,45,-30,"N",recipe="concrete"); l.hand(44,-28,"S"); l.add("steel-chest",44,-27); l.hand(45,-28,"S"); l.add("steel-chest",45,-27); l.hand(46,-28,"N"); l.add(P,46,-27)
    for p in ((28,-26),(27,-29),(23,-29),(19,-29),(15,-29),(31,-28),(35,-28),(43,-28)): l.pole(*p)
    l.save()
    l=L("x"); wheel(l,38,-11,{"iron-plate":20,"copper-plate":20,"engine-unit":10,"electronic-circuit":60,"steel-plate":10,"advanced-circuit":10},
        {"N":(A2,"processing-unit"),"E":(CH,"battery"),"W":(A2,"electric-engine-unit"),"S":(A2,"flying-robot-frame")},give=["WS","ES"],
        out={"Nc":("processing-unit",250),"Wd":("electric-engine-unit",250),"Sa":("flying-robot-frame",40)},chest=P); l.save()
    l=L("c1b"); wheel(l,28,-11,{"coal":20,"copper-plate":60,"electronic-circuit":40,"steel-plate":10},
        {"W":(A2,"low-density-structure")},give=["NW"],out={"Wb":("low-density-structure",120)},chest=P); l.save()
    l=L("b1e"); l.hand(28+4,38+1,"N",limit=("engine-unit",60)); l.save()
    l=L("gc")
    for x in (-12,-4): l.add(A2,x,31,recipe="copper-cable"); l.hand(x,33,"S",kind=F)
    l.add(A2,-8,31,recipe="electronic-circuit"); l.hand(-8,33,"S",kind=LG); l.hand(-9,33,"S",kind=LG)
    for y in (30,31): l.hand(-10,y,"W",kind=F); l.hand(-6,y,"E",kind=F)
    l.hand(-8,29,"S",kind=F,limit=("electronic-circuit",400)); l.add(P,-8,28); l.pole(-10,32); l.pole(-6,32)
    l.belt((1,40),(-13,40)); l.belt((-14,40),(-14,36)); l.belt((-14,35),(0,35)); l.save()      # the iron trunk makes a loop west, under the circuits
    # steel, straight off the iron trunk (x=1) with coal from the belt beside it (x=2)
    l=L("steel6")
    for y in (58,61,64):
        l.add("steel-furnace",-1,y+1); l.hand(0,y,"E"); l.hand(0,y+1,"E",kind=LG); l.hand(-3,y,"E",limit=("steel-plate",2500)); l.add(P,-4,y); l.pole(0,y+2)
    for y in (58,61,65):
        l.add("steel-furnace",5,y+1); l.hand(3,y,"W"); l.hand(3,y+1,"W",kind=LG); l.hand(6,y,"W",limit=("steel-plate",2500)); l.add(P,7,y)
    l.add("electric-mining-drill",-6,68,"E"); l.add(P,-4,68); l.save()
    # the furnace wheel keeps its brick arm; the other three become two blue makers and a red circuit
    IR=[-5-3*i for i in range(11)]
    l=row("iron3",IR,74,south=True,furnace="steel-furnace"); l.save()
    l=L("k"); wheel(l,8,28,{"stone":20,"coal":10,"engine-unit":12,"advanced-circuit":18,"sulfur":8,"copper-cable":24,"plastic-bar":12,"electronic-circuit":12},
        {"E":(A2,"chemical-science-pack"),"S":(A2,"chemical-science-pack"),"N":(A2,"advanced-circuit")},
        out={"Ea":("chemical-science-pack",150),"Sa":("chemical-science-pack",150),"Nc":("advanced-circuit",300)},chest=P); l.save()
    l=L("plastic"); l.hand(29,-15,"W",limit=("plastic-bar",200)); l.add(P,30,-15); l.save()
    l=L("brick"); l.hand(5,27,"S",limit=("stone-brick",700)); l.raw()
    l=L("sul"); l.hand(28,-19,"N",limit=("sulfur",1500)); l.raw()
    plan("s07",'''# Stage 7: advanced oil and everything a silo is made of.
from s06
on keep repeat 1m when alert no-research do research fast-inserter advanced-material-processing-2 low-density-structure processing-unit rocket-fuel rocket-silo research-speed-1 research-speed-2
[
  paste out/brick.fkp @0,0 ghosts
  {{mk('long-handed-inserter',20)}}
  {{mk('steel-furnace',6)}}
  s: paste out/steel6.fkp @0,0 ghosts force
  paste out/plastic.fkp @0,0 ghosts
  when built s
  decon 10,27,11,30
  decon 9,28,9,28
  decon 8,29,8,29
  decon 8,30,10,31
  decon 7,25,8,26
  decon 8,27,8,27
  decon 6,26,6,26
  at +40s
  k: paste out/k.fkp @0,0 ghosts force
  {{mk('electric-mining-drill',11)}}
  {{mk('steel-furnace',28)}}
  paste out/iron3.fkp @0,0 ghosts force
  upgrade @-5,77 stone-furnace steel-furnace
  upgrade @-8,77 stone-furnace steel-furnace
  upgrade @-11,77 stone-furnace steel-furnace
  upgrade @-14,77 stone-furnace steel-furnace
  upgrade @-17,77 stone-furnace steel-furnace
  upgrade @-20,77 stone-furnace steel-furnace
  upgrade @-23,77 stone-furnace steel-furnace
  upgrade @-26,77 stone-furnace steel-furnace
  upgrade @-29,77 stone-furnace steel-furnace
  upgrade @-32,77 stone-furnace steel-furnace
  upgrade @-35,77 stone-furnace steel-furnace
  upgrade @-40,31 stone-furnace steel-furnace
  upgrade @-43,31 stone-furnace steel-furnace
  upgrade @-46,31 stone-furnace steel-furnace
  upgrade @-49,31 stone-furnace steel-furnace
  upgrade @-52,31 stone-furnace steel-furnace
  upgrade @-55,31 stone-furnace steel-furnace
  {{mk('steel-chest',16)}}
  a: paste out/steam.fkp @0,0 ghosts force
  b: paste out/oil2.fkp @0,0 ghosts force
  decon 1,36,1,39
  g: paste out/gc.fkp @0,0 ghosts force
  h: paste out/b1e.fkp @0,0 ghosts
  paste out/sul.fkp @0,0 ghosts
  recipe @9,-17 oil-refinery advanced-oil-processing
  recipe @17,-17 oil-refinery advanced-oil-processing
  when built b and built g
  carry iron-plate 200 in @42,-29
  carry sulfur 200 in @42,-28
  carry stone-brick 500 in @44,-27
  carry iron-ore 100 in @45,-27
  when research processing-unit
  x: paste out/x.fkp @0,0 ghosts force
  c: paste out/c1b.fkp @0,0 ghosts force
  when built x and built c
  save s07a
  when have processing-unit >= 5
  save s07
  stop
]
end +300m
''')
