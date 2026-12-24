"""Stage 7c: copper from the west field (7.5 million at -416..-385, 195..239) the way of 7b, taps on both plate trunks, and rocket fuel in earnest."""
from gen import *
from s04 import A2
P="passive-provider-chest"; F="fast-inserter"; B="big-electric-pole"; CH="chemical-plant"
def clump(n,pts):
    l=L(n)
    for x,y in pts: l.add("gun-turret",x,y,"N")
    l.raw()
if __name__=="__main__":
    l=L("westline"); Y=214; X=-112
    for x,y in ((-66,40),(-109,40),(-109,88),(-109,136),(-109,184),(-120,218),(-168,218),(-216,218),(-264,218),(-312,218),(-360,218),(-404,226)): l.add("roboport",x,y)
    for y in range(40,185,24): l.pole(-106,y,B)
    l.pole(-63,40,B); l.pole(-86,40,B); l.pole(-108,207,B)
    for x in range(-117,-382,-24): l.pole(x,218,B)
    l.pole(-401,226,B); l.pole(-59,31); l.pole(-60,37); l.save()
    l=L("westbelt"); l.belt((-412,Y),(X-1,Y)); l.belt((X,Y),(X,35)); l.belt((X,34),(-57,34)); l.save()
    l=L("ports7d"); l.add("roboport",-410,190); l.add("roboport",-436,250); l.pole(-414,198); l.pole(-413,193)
    for x,y in ((-408,223),(-416,223),(-416,215),(-416,207),(-415,202),(-424,227),(-427,231),(-430,235),(-433,242),(-434,247)): l.pole(x,y)
    l.save()
    l=L("westmine")
    for x0 in (-413,-406,-399,-392):
        for x in (x0+1,x0+4):
            l.add("electric-mining-drill",x,Y-6,"S"); l.add("electric-furnace",x,Y-3); l.hand(x,Y-1,"N")
            l.add("electric-mining-drill",x,Y+6,"N"); l.add("electric-furnace",x,Y+3); l.hand(x,Y+1,"S")
        l.pole(x0+6,Y-4); l.pole(x0+6,Y+4)
    l.pole(-414,Y-4); l.pole(-414,Y+4); l.save()
    l=L("homecopper")      # the untouched south of the home field, a bridge until the west is dug
    for x in (-50,-47,-44,-41): l.add("electric-mining-drill",x,40,"N"); l.add("electric-furnace",x,37); l.hand(x,35,"S")
    for x in (-49,-43): l.pole(x,35); l.pole(x,42)
    l.save()
    l=L("westguard")      # biters came at the mine from nests twenty cells north within minutes: turrets first
    for x in (-414,-408,-402,-396,-390,-384): l.add("gun-turret",x,202,"N"); l.add("gun-turret",x,232,"N")
    for y in (208,214,220,226): l.add("gun-turret",-420,y,"N"); l.add("gun-turret",-380,y+1,"N")
    l.raw()
    clump("clumpA",[(x,y) for y in (183,186) for x in range(-428,-400,4)]); clump("clumpB",[(x,y) for y in (168,171) for x in range(-428,-400,4)])
    clump("clumpC",[(x,y) for x in (-452,-449) for y in range(258,286,4)]); clump("clumpD",[(x,y) for x in (-464,-461) for y in range(258,286,4)])
    l=L("taps")
    for x in (-27,-26,-25,-23,-22,-21): l.hand(x,33,"S",kind=F,limit=("copper-plate",5000)); l.add(P,x,32)
    for x in (-12,-11,-10,-8,-7,-6): l.hand(x,41,"N",kind=F,limit=("iron-plate",8000)); l.add(P,x,42)
    l.pole(-9,41); l.pole(-10,37); l.save()
    l=L("fuel2"); l.add("roboport",58,-36); l.pole(55,-37); pipes(l,(34,-34),(34,-35),(53,-35))
    for x in (36,44,52): l.add(CH,x,-37,"S",recipe="solid-fuel-from-light-oil")
    for x in (40,48): l.add(A2,x,-37,"S",recipe="rocket-fuel"); l.hand(x,-39,"S",limit=("rocket-fuel",400)); l.add(P,x,-40)
    for x,d in ((38,"W"),(42,"E"),(46,"W"),(50,"E")): l.hand(x,-37,d); l.pole(x,-39)
    pipes(l,(30,-25),(31,-25),(31,-23)); l.add(CH,32,-21,"N",recipe="solid-fuel-from-petroleum-gas"); l.hand(32,-19,"N"); l.add(P,32,-18); l.pole(30,-19); l.pole(36,-33)
    l.save()
    l=L("crack2"); l.add("roboport",4,-28); l.pole(8,-29)      # light oil is cracked only when there is rocket fuel enough
    for x in (17,21): l.add(CH,x,-29,"N",recipe="light-oil-cracking",connect_to_logistic_network="true",logistic_condition=cond("rocket-fuel",">",200))
    l.save()
    plan("s07c",'''# Stage 7c: copper from the far west field, taps on the trunks, rocket fuel.
from s07b
on keep repeat 1m when alert no-research do research gun-turret physical-projectile-damage-1 weapon-shooting-speed-1 military-2 physical-projectile-damage-2 weapon-shooting-speed-2 worker-robots-speed-2 modules quality-module rocket-silo electric-energy-accumulators solar-energy research-speed-1 research-speed-2 advanced-material-processing-2
on hand repeat 5m when free inserter >= 1 do paste inserter @18,29 N ghosts
on acid repeat 20m when free sulfur >= 200 do carry sulfur 200 in @42,-28
on acid2 repeat 3h when free iron-plate >= 200 do carry iron-plate 200 in @42,-29
on arm repeat 1m when done q do game --file lua/arm.lua n=20 low=10
[
  {{mk('electric-furnace',4)}}
  {{mk('electric-mining-drill',4)}}
  paste out/homecopper.fkp @0,0 ghosts force
  {{mk('fast-inserter',12)}}
  {{mk('passive-provider-chest',17)}}
  {{mk('chemical-plant',4)}}
  {{mk('assembling-machine-1',2)}}
  {{mk('assembling-machine-2',2)}}
  {{mk('iron-stick',188)}}
  {{mk('medium-electric-pole',45,copper_cable=40)}}
  f: paste out/fuel2.fkp @0,0 ghosts force
  paste out/taps.fkp @0,0 ghosts force
  when built f
  paste out/crack2.fkp @0,0 ghosts
  {{mk('iron-stick',200)}}
  {{mk('big-electric-pole',23)}}
  {{mk("roboport",13)}}
  p: paste out/westline.fkp @0,0 ghosts force
  {{mk('transport-belt',560)}}
  b: paste out/westbelt.fkp @0,0 ghosts force
  {{mk('electric-furnace',16)}}
  {{mk('electric-mining-drill',16)}}
  {{mk('inserter',30)}}
  when research military-2
  {{mk('gun-turret',28)}}
  {{mk('firearm-magazine',400)}}
  {{mk('roboport',2)}}
  {{mk('iron-stick',40)}}
  {{mk('medium-electric-pole',10,copper_cable=40)}}
  when built p
  q: paste out/ports7d.fkp @0,0 ghosts force
  when built q
  ca: paste out/clumpA.fkp @0,0 ghosts force
  {{mk('gun-turret',15)}}
  at +3m
  cb: paste out/clumpB.fkp @0,0 ghosts force
  {{mk('gun-turret',16)}}
  {{mk('firearm-magazine',401)}}
  at +3m
  cc: paste out/clumpC.fkp @0,0 ghosts force
  decon -430,182,-400,188
  {{mk('gun-turret',17)}}
  at +5m
  cd: paste out/clumpD.fkp @0,0 ghosts force
  {{mk('gun-turret',20)}}
  {{mk('firearm-magazine',402)}}
  guard: paste out/westguard.fkp @0,0 ghosts force
  when built guard
  at +3m
  save s07c1
  m: paste out/westmine.fkp @0,0 ghosts force
  when built m and built b
  save s07c
  stop
]
end +600m
''')
