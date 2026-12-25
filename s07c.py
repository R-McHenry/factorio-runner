"""Stage 7c: copper from the west field (7.5 million at -416..-385, 195..239) the way of 7b, taps on both plate trunks, and rocket fuel in earnest."""
from gen import *
from s04 import A2
P="passive-provider-chest"; F="fast-inserter"; B="big-electric-pole"; CH="chemical-plant"
def fort(n,at,links):
    """n_a: at each point an iron chest (lua/fort.lua asks rounds for it), a pole and four hands; n_b: the four turrets round it, laid when the chests are full. links: runs of poles"""
    a=L(n+"_a"); b=L(n+"_b")
    for (x,y),(X,Y) in links:
        k=math.ceil(math.dist((x,y),(X,Y))/8.4)
        for i in range(1,k+1): a.pole(round(x+(X-x)*i/k),round(y+(Y-y)*i/k))
    for x,y in at:
        a.add("iron-chest",x,y); a.pole(x+1,y+1)
        for dx,dy,d in ((1,0,"W"),(-1,0,"E"),(0,1,"N"),(0,-1,"S")): a.hand(x+dx,y+dy,d)
        for dx,dy in ((3,0),(-2,0),(0,-2),(0,3)): b.add("gun-turret",x+dx,y+dy,"N")
    a.save(); b.raw()
if __name__=="__main__":
    l=L("westline2"); Y=214; X=-112
    for x,y in ((-66,40),(-109,40),(-109,88),(-109,136),(-109,184),(-120,218),(-168,218),(-216,218),(-264,218),(-312,218),(-360,218),(-379,229)): l.add("roboport",x,y)
    for y in range(40,185,24): l.pole(-106,y,B)
    l.pole(-63,40,B); l.pole(-86,40,B); l.pole(-108,207,B)
    for x in range(-117,-382,-24): l.pole(x,218,B)
    l.pole(-382,223); l.pole(-382,229); l.pole(-59,31); l.pole(-60,37); l.save()
    l=L("westbelt"); l.belt((-412,Y),(X-1,Y)); l.belt((X,Y),(X,35)); l.belt((X,34),(-57,34)); l.save()
    fort("fortH",[(-421,203),(-411,202),(-401,202),(-391,202),(-425,214),(-426,224),(-418,242),(-400,242),(-375,210),(-376,224)],
        [((-381,218),(-374,211)),((-374,211),(-390,203)),((-390,203),(-400,203)),((-400,203),(-410,203)),((-410,203),(-420,204)),((-420,204),(-424,215)),((-424,215),(-425,225)),((-374,211),(-375,225)),((-375,225),(-382,229)),((-382,229),(-383,239)),((-383,239),(-399,243)),((-399,243),(-417,243))])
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
on arm repeat 3m when free firearm-magazine >= 1 do game --file lua/fort.lua n=80 low=40
on hand repeat 5m when free inserter >= 1 do paste inserter @18,29 N ghosts
on acid repeat 20m when free sulfur >= 200 do carry sulfur 200 in @42,-28
on acid2 repeat 3h when free iron-plate >= 200 do carry iron-plate 200 in @42,-29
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
  p: paste out/westline2.fkp @0,0 ghosts force
  {{mk('transport-belt',560)}}
  b: paste out/westbelt.fkp @0,0 ghosts force
  {{mk('electric-furnace',16)}}
  {{mk('electric-mining-drill',16)}}
  {{mk('inserter',30)}}
  when research weapon-shooting-speed-2
  {{mk('firearm-magazine',900)}}
  {{mk('gun-turret',40)}}
  {{mk('inserter',56)}}
  {{mk('iron-chest',10)}}
  {{mk('iron-stick',140)}}
  {{mk('medium-electric-pole',34,copper_cable=40)}}
  when built p
  g1: paste out/fortH_a.fkp @0,0 ghosts force
  when built g1
  g2: paste out/fortH_b.fkp @0,0 ghosts force
  {{mk('firearm-magazine',901)}}
  when built g2
  at +30m
  save s07c1
  m: paste out/westmine.fkp @0,0 ghosts force
  when built m and built b
  save s07c
  stop
]
end +6000m
''')
