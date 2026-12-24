"""Stage 13: Gleba's silo and its packs home, labs that take them, a second maker of yellow packs, epic quality researched; wheels that make modules of better
quality out of Fulgora's better circuits."""
from gen import *
from s04 import A2
import re
P="passive-provider-chest"; F="fast-inserter"
KEEP=re.search(r'KEEP="([^"]+)"',open(H+"/s10.py").read()).group(1)+" recycling electromagnetic-science-pack epic-quality quality-module-2 speed-module automation-3 research-speed-5 quality-module-3"
KEEP=KEEP.replace("quality-module logistic-system","epic-quality quality-module logistic-system",1)
Y=dict(req={"processing-unit":8,"low-density-structure":12,"electronic-circuit":12,"steel-plate":10,"battery":10,"electric-engine-unit":6,"flying-robot-frame":4},
    arms={"E":(A2,"flying-robot-frame"),"S":(A2,"utility-science-pack"),"N":(A2,"utility-science-pack"),"W":(A2,"flying-robot-frame")},give=["ES","WN"],
    out={"Sa":("utility-science-pack",150),"Nb":("utility-science-pack",150)})
PACKS=["automation","logistic","chemical","space","production","utility","agricultural","electromagnetic"]
QS={"uncommon":(62,13),"rare":(72,13),"epic":(82,13)}
if __name__=="__main__":
    l=L("east2")
    for x,y in ((66,18),(72,20) if 0 else (67,20),(93,17),(105,24) if 0 else (103,22)): l.pole(x,y)
    k=dict(Y); wheel(l,98,14,k.pop("req"),k.pop("arms"),chest=P,feed=F,**k); l.save()
    for n,(cx,cy) in (("lab4",(114,22)),("lab3",(114,40))):
        l=L("w_"+n)
        if n=="lab3": l.pole(107,38) if 0 else l.pole(104,36); l.pole(110,34)
        else: l.pole(109,28)
        wheel(l,cx,cy,{p+"-science-pack":10 for p in PACKS},{a:("lab",None) for a in "ESWN"},feed=F)
        for (x,y),(hx,hy),d in (((7,-1),(5,-1),"W"),((1,7),(1,5),"N"),((-1,-7),(-1,-5),"S")): l.add("lab",cx+x,cy+y); l.hand(cx+hx,cy+hy,d)
        l.pole(cx+5,cy+1); l.pole(cx+3,cy+5); l.pole(cx-3,cy-5); l.save()
    for q,(cx,cy) in QS.items():
        l=L("q_"+q); r=lambda n:f"{n}:{q}"
        wheel(l,cx,cy,{f"{n}@{q}":c for n,c in (("electronic-circuit",20),("advanced-circuit",20),("processing-unit",10),("quality-module",8))},
            {"N":(A2,r("quality-module")),"E":(A2,r("quality-module")),"S":(A2,r("quality-module-2")),"W":(A2,r("speed-module"))},chest=P,feed=F,
            out={"Nb":(f"quality-module@{q}",60),"Ea":(f"quality-module@{q}",60),"Sa":(f"quality-module-2@{q}",60),"Wb":(f"speed-module@{q}",20)}); l.save()
    G2="steel-plate=1000 concrete=1000 processing-unit=300 electric-engine-unit=200 pipe=100 low-density-structure=100 rocket-fuel=100 fast-inserter=4 requester-chest=4 medium-electric-pole=20"
    QN=" ".join(f"{n}@{q}=400:20" for q in ("uncommon","rare","epic") for n in ("electronic-circuit","advanced-circuit","processing-unit","steel-plate","iron-plate","copper-plate","low-density-structure","battery","plastic-bar","holmium-ore"))
    plan("s13",'''# Stage 13: packs from Gleba, epic quality, better modules.
from s12
on fort0 repeat 10m when have firearm-magazine >= 20 do game --file lua/fort2.lua n=80 low=15
on arm repeat 10m when have firearm-magazine >= 20 do game --file lua/arm.lua on=gleba n=10 low=5
on keep repeat 10m when alert no-research do research {{KEEP}}
on auto repeat 30m when stands rocket-silo >= 1 do game --file lua/autosilo.lua
on hand repeat 10m when free fast-inserter >= 1 do paste fast-inserter @18,29 N ghosts
on west repeat 2h when free firearm-magazine >= 300 do carry firearm-magazine 200 in @-105,139 --name steel-chest
on west2 repeat 4h when free gun-turret >= 6 do carry gun-turret 5 in @-105,139 --name steel-chest
on west3 repeat 4h when free construction-robot >= 6 do carry construction-robot 5 in @-105,139 --name steel-chest
on wire repeat 10m when stands rocket-silo >= 1 do game --file lua/hubwire.lua
on toss repeat 10m when stands rocket-silo >= 1 do game --file lua/toss.lua keep=16
on east1 repeat 30m when free firearm-magazine >= 500 do carry firearm-magazine 200 in @136,-63 --name steel-chest
on east2 repeat 4h when free gun-turret >= 6 do carry gun-turret 4 in @136,-63 --name steel-chest
on east3 repeat 4h when free construction-robot >= 6 do carry construction-robot 4 in @136,-63 --name steel-chest
on f1 repeat 1m when done rs do game --file lua/flag.lua on=gleba need=rocket-silo:1 from=g-chambers label=g-silo
on qa repeat 30m when done qs do game --file lua/modules.lua in=assembling-machine-2 item=quality-module n=2 box=56,6,88,20
[
  {{mk('assembling-machine-1',16,hand='fast-inserter')}}
  {{mk('assembling-machine-2',16,hand='fast-inserter')}}
  {{mk('fast-inserter',62,hand='fast-inserter')}}
  {{mk('requester-chest',10,hand='fast-inserter')}}
  {{mk('passive-provider-chest',12,hand='fast-inserter')}}
  {{mk('iron-stick',200,hand='fast-inserter')}}
  {{mk('medium-electric-pole',48,hand='fast-inserter',copper_cable=40)}}
  {{mk('lab',14,hand='fast-inserter')}}
  paste out/east2.fkp @0,0 ghosts force
  paste out/w_lab4.fkp @0,0 ghosts force
  paste out/w_lab3.fkp @0,0 ghosts force
  request @88,40 requester-chest automation-science-pack=10 logistic-science-pack=10 chemical-science-pack=10 space-science-pack=10 production-science-pack=10 utility-science-pack=10 agricultural-science-pack=10 electromagnetic-science-pack=10
  qs: paste out/q_uncommon.fkp @0,0 ghosts force
  paste out/q_rare.fkp @0,0 ghosts force
  game --file lua/cargo.lua on=swift list=3 from=fulgora electromagnetic-science-pack=1000:200 holmium-plate=200:50
  game --file lua/cargo.lua on=swift list=6 from=fulgora {{QN}}
  game --file lua/cargo.lua pad=nauvis list=4 {{QN}}
  game --file lua/cargo.lua on=swift list=5 from=gleba agricultural-science-pack=2000:200
  game --file lua/cargo.lua pad=nauvis list=3 agricultural-science-pack=2000
]
[
  game --file lua/cargo.lua on=swift list=2 from=nauvis {{G2}}
  game --file lua/cargo.lua pad=gleba list=2 {{G2}}
  game --file lua/route.lua name=swift nauvis:loaded,firearm-magazine>600 gleba:quiet>300 nauvis:quiet>300,firearm-magazine>600 fulgora:quiet>300
  rs: decon -35,-305,-35,-305 on gleba
  recipe @-37,-304 assembling-machine-2 rocket-silo on gleba
  at +20s
  request @-34,-305 requester-chest steel-plate=1000 concrete=1000 processing-unit=200 electric-engine-unit=200 pipe=100 on gleba
  paste fast-inserter @-35,-305 E ghosts on gleba
  when arrived g-silo
  paste out/gleba_silo.fkp @0,0 ghosts force on gleba
  game --file lua/cargo.lua on=swift list=2 from=nauvis processing-unit=200 low-density-structure=200 rocket-fuel=200
  game --file lua/cargo.lua pad=gleba list=2 processing-unit=200 low-density-structure=200 rocket-fuel=200
  save s13a
  when have agricultural-science-pack >= 200
  save s13b
  when research epic-quality
  paste out/q_epic.fkp @0,0 ghosts force
  save s13
  stop
]
end +600m
''',KEEP=KEEP,G2=G2,QN=QN)
