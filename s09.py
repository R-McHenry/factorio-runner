"""Stage 9: requester chests at last (logistic-system), and with them a street of wheels to the east: military, production and utility packs,
modules (quality among them), more blue, more red circuits, low density structure, labs."""
from gen import *
from s04 import A2
P="passive-provider-chest"; F="fast-inserter"; CH="chemical-plant"
SITE={"mil":(48,26),"purple":(58,26),"yellow":(68,26),"mods":(78,26),"b2":(48,40),"b3":(58,40),"rc2":(68,40),"lds2":(78,40),"parts":(88,26),"lab2":(88,40)}
W={
 "mil":dict(req={"iron-plate":40,"copper-plate":10,"steel-plate":10,"coal":40,"stone-wall":20},arms={"N":(A2,"firearm-magazine"),"E":(A2,"piercing-rounds-magazine"),"S":(A2,"military-science-pack"),"W":(A2,"grenade")},
    give=["NE","ES","WS"],out={"Sa":("military-science-pack",150),"Nb":("firearm-magazine",1000)}),
 "purple":dict(req={"iron-plate":30,"stone":40,"steel-plate":60,"advanced-circuit":10,"stone-brick":20,"productivity-module":4},arms={"N":(A2,"iron-stick"),"W":(A2,"rail"),"E":(A2,"electric-furnace"),"S":(A2,"production-science-pack")},
    give=["NW","WS","ES"],out={"Sa":("production-science-pack",150),"Ea":("electric-furnace",20)}),
 "yellow":dict(req={"processing-unit":8,"low-density-structure":12,"electronic-circuit":12,"steel-plate":10,"battery":10,"electric-engine-unit":6,"stone-brick":40,"flying-robot-frame":4},
    arms={"E":(A2,"flying-robot-frame"),"S":(A2,"utility-science-pack"),"N":(A2,"stone-wall")},give=["ES"],out={"Sa":("utility-science-pack",150),"Nb":("stone-wall",100),"Ea":("flying-robot-frame",30)}),
 "mods":dict(req={"electronic-circuit":40,"advanced-circuit":40},arms={"N":(A2,"speed-module"),"E":(A2,"productivity-module"),"S":(A2,"quality-module"),"W":(A2,"efficiency-module")},
    out={"Nb":("speed-module",20),"Ea":("productivity-module",40),"Sa":("quality-module",60),"Wb":("efficiency-module",20)}),
 "rc2":dict(req={"copper-plate":40,"electronic-circuit":40,"plastic-bar":40},arms={"N":(A2,"copper-cable"),"E":(A2,"advanced-circuit"),"S":(A2,"advanced-circuit"),"W":(A2,"advanced-circuit")},
    give=["NE","NW"],out={"Ea":("advanced-circuit",600),"Sa":("advanced-circuit",600),"Wb":("advanced-circuit",600)}),
 "lds2":dict(req={"copper-plate":160,"steel-plate":20,"plastic-bar":40},arms={a:(A2,"low-density-structure") for a in "NESW"},
    out={k:("low-density-structure",400) for k in ("Ea","Sa","Wb","Nb")}),
 "parts":dict(req={"iron-plate":60,"copper-plate":40,"iron-gear-wheel":40,"electronic-circuit":40,"steel-plate":40,"copper-cable":40,"flying-robot-frame":4},
    arms={"N":(A2,"iron-gear-wheel"),"E":(A2,"gun-turret"),"S":(A2,"space-platform-foundation"),"W":(A2,"construction-robot")},give=["NE"],
    out={"Ea":("gun-turret",40),"Sa":("space-platform-foundation",300),"Wb":("construction-robot",12)}),
}
W["b2"]=dict(req={"engine-unit":16,"advanced-circuit":24,"sulfur":8},arms={k:(A2,"chemical-science-pack") for k in "NESW"},out={k:("chemical-science-pack",200) for k in ("Ea","Sa","Wb","Nb")})
W["b3"]=dict(req={"iron-plate":20,"steel-plate":20,"iron-gear-wheel":20},arms={"N":(A2,"pipe"),"E":(A2,"engine-unit"),"W":(A2,"engine-unit"),"S":(A2,"engine-unit")},give=["NE","NW","ES"],out={k:("engine-unit",100) for k in ("Ea","Sa","Wb")})
PACKS=["automation","logistic","chemical","space","military","production","utility","agricultural","metallurgic","electromagnetic","cryogenic"]
if __name__=="__main__":
    l=L("east"); l.add("roboport",63,33)
    for x,y in ((45,20),(53,22),(53,30),(53,37),(60,33),(66,33),(73,33),(83,33)): l.pole(x,y)
    l.save()
    for n,k in W.items():
        k=dict(k); req=k.pop("req"); l=L("w_"+n); wheel(l,*SITE[n],req,k.pop("arms"),chest=P,feed=F,**k); l.save()
    l=L("w_lab2"); cx,cy=SITE["lab2"]; wheel(l,cx,cy,{p+"-science-pack":10 for p in PACKS[:7]},{a:("lab",None) for a in "ESWN"},feed=F)
    for (x,y),(hx,hy),d in (((7,-1),(5,-1),"W"),((1,7),(1,5),"N"),((-1,-7),(-1,-5),"S")): l.add("lab",cx+x,cy+y); l.hand(cx+hx,cy+hy,d); 
    l.pole(cx+5,cy+1); l.pole(cx+3,cy+5); l.pole(cx-3,cy-5); l.save()
    print({n:len([e for e in open(f"{H}/out/w_{n}.fkp") if e.startswith("e ")]) for n in SITE})
    l=L("conc"); l.req(44,-27,{"stone-brick":40}); l.req(45,-27,{"iron-ore":20}); l.hand(46,-28,"N",limit=("concrete",1500))
    pipes(l,(46,-32),(49,-32)); l.add(A2,49,-30,"N",recipe="refined-concrete"); l.hand(49,-28,"S"); l.req(49,-27,{"concrete":40,"iron-stick":16,"steel-plate":4}); l.hand(50,-28,"N",limit=("refined-concrete",200)); l.add(P,50,-27)
    l.req(42,-29,{"iron-plate":20}); l.req(42,-28,{"sulfur":50}); l.pole(48,-28); l.save()
    # the one drill that filled the coal chest ran dry at about 25 h: four on a short belt to a chest the robots reach
    l=L("coal5"); l.belt((54,49),(43,49)); l.hand(42,49,"E",kind=F,limit=("coal",2400)); l.add(P,41,49)
    for x,y,d in ((50,47,"S"),(53,47,"S"),(50,51,"N"),(53,51,"N")): l.add("electric-mining-drill",x,y,d)
    l.pole(48,48); l.pole(42,48); l.save()
    # the west's depot lets poles, belts and ports through as well (one lost big pole had stopped all copper)
    l=L("depot2"); l.hand(-106,166,"N",only=["firearm-magazine","gun-turret","big-electric-pole","medium-electric-pole","transport-belt"]); l.raw()
    l=L("fuelin"); l.req(49,-40,{"solid-fuel":30}); l.hand(49,-39,"N"); l.raw()
    l=L("silofeed")
    for y,i in ((10,"low-density-structure"),(12,"processing-unit"),(14,"rocket-fuel")): l.req(44,y,{i:50})
    l.raw()
    plan("s09",'''# Stage 9: requester chests, the east street, quality modules, rounds and the packs behind them.
from s08
on keep repeat 10m when alert no-research do research quality-module logistic-system construction-robotics gun-turret efficiency-module military military-2 stone-wall military-science-pack productivity-module physical-projectile-damage-1 weapon-shooting-speed-1 physical-projectile-damage-2 weapon-shooting-speed-2 space-platform-thruster logistics-2 railway planet-discovery-fulgora production-science-pack utility-science-pack physical-projectile-damage-3 weapon-shooting-speed-3 physical-projectile-damage-4 weapon-shooting-speed-4 worker-robots-storage-1 landfill planet-discovery-gleba research-speed-3 research-speed-4 quality-module-2 physical-projectile-damage-5 weapon-shooting-speed-5 automation-3
on arm repeat 10m when have firearm-magazine >= 20 do game --file lua/fort2.lua n=80 low=15
on hand repeat 10m when free fast-inserter >= 1 do paste fast-inserter @18,29 N ghosts
on west repeat 2h when free firearm-magazine >= 300 do carry firearm-magazine 200 in @-105,139 --name steel-chest
on west2 repeat 4h when free gun-turret >= 6 do carry gun-turret 5 in @-105,139 --name steel-chest
on west3 repeat 4h when free construction-robot >= 6 do carry construction-robot 5 in @-105,139 --name steel-chest
on wire repeat 10m when stands rocket-silo >= 1 do game --file lua/hubwire.lua
on toss repeat 10m when stands rocket-silo >= 1 do game --file lua/toss.lua keep=16
on east1 repeat 30m when free firearm-magazine >= 500 do carry firearm-magazine 200 in @136,-63 --name steel-chest
on east2 repeat 4h when free gun-turret >= 6 do carry gun-turret 4 in @136,-63 --name steel-chest
on east3 repeat 4h when free construction-robot >= 6 do carry construction-robot 4 in @136,-63 --name steel-chest
on acid repeat 20m when free sulfur >= 200 and stands requester-chest < 12 do carry sulfur 200 in @42,-28
on acid2 repeat 3h when free iron-plate >= 200 and stands requester-chest < 12 do carry iron-plate 200 in @42,-29
[
  request @20,2 cargo-landing-pad space-science-pack=1000
  upgrade @38,-12 inserter fast-inserter
  upgrade @27,-11 inserter fast-inserter
  request @38,-11 requester-chest iron-plate=20 copper-plate=20 steel-plate=10 electronic-circuit=160 advanced-circuit=16 engine-unit=10
  request @28,-11 requester-chest coal=20 copper-plate=160 steel-plate=16 electronic-circuit=40
  {{mk('assembling-machine-1',26)}}
  {{mk('assembling-machine-2',36)}}
  {{mk('inserter',55)}}
  {{mk('fast-inserter',45)}}
  {{mk('iron-stick',188)}}
  {{mk('medium-electric-pole',45,copper_cable=40)}}
  {{mk('passive-provider-chest',15)}}
  {{mk('electric-mining-drill',4)}}
  paste out/coal5.fkp @0,0 ghosts force
  {{mk('logistic-robot',50)}}
  carry logistic-robot 50 in @18,48
  {{mk('construction-robot',20)}}
  carry construction-robot 20 in @54,-36 --name steel-chest
  {{mk('construction-robot',15)}}
  carry construction-robot 15 in @-105,139 --name steel-chest
  paste out/depot2.fkp @0,0 ghosts force
  {{mk('big-electric-pole',6)}}
  carry big-electric-pole 6 in @-105,139 --name steel-chest
  at +1m
  {{mk('medium-electric-pole',10,copper_cable=40)}}
  carry medium-electric-pole 10 in @-105,139 --name steel-chest
  request @38,-11 requester-chest iron-plate=20 copper-plate=20 steel-plate=10 electronic-circuit=100 advanced-circuit=16 engine-unit=10
  when research logistic-system
  {{mk('iron-stick',300)}}
  {{mk('steel-chest',40)}}
  {{mk('requester-chest',19)}}
  paste out/east.fkp @0,0 ghosts force
  paste out/w_rc2.fkp @0,0 ghosts force
  paste out/w_mods.fkp @0,0 ghosts force
  paste out/w_b2.fkp @0,0 ghosts force
  paste out/w_b3.fkp @0,0 ghosts force
  paste out/w_mil.fkp @0,0 ghosts force
  decon 44,10,44,14
  decon 44,-27,45,-27
  decon 42,-29,42,-28
  at +20s
  paste out/silofeed.fkp @0,0 ghosts
  paste out/conc.fkp @0,0 ghosts force
  paste out/fuelin.fkp @0,0 ghosts
  paste out/w_lds2.fkp @0,0 ghosts force
  paste out/w_parts.fkp @0,0 ghosts force
  paste out/w_purple.fkp @0,0 ghosts force
  w: paste out/w_yellow.fkp @0,0 ghosts force
  {{mk('lab',7)}}
  z: paste out/w_lab2.fkp @0,0 ghosts force
  when built w and built z
  save s09
  stop
]
end +6000m
''')
