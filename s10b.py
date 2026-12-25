"""Stage 10b: the rest of stage 10, after its ten game hours were up: goods for Fulgora, the flight, the camp."""
from gen import *
import re
_s=open(H+"/s10.py").read()
KEEP=re.search(r'KEEP="([^"]+)"',_s).group(1); CAMP=re.search(r'CAMP="([^"]+)"',_s).group(1); LATER=re.search(r'LATER="([^"]+)"',_s).group(1)
AB=",".join(w.replace("=",":") for w in CAMP.split())+",spidertron:1"
def add(a,b):
    d={}
    for w in (a+" "+b).split(): k,v=w.split("="); d[k]=d.get(k,0)+int(v)
    return " ".join(f"{k}={v}" for k,v in d.items())
if __name__=="__main__":
    # bricks where the stone is: a drill into a furnace, twice (walls for military packs)
    l=L("bricks"); F="fast-inserter"; P="passive-provider-chest"
    l.add("electric-mining-drill",66,-21,"E"); l.add("electric-furnace",69,-21); l.hand(71,-21,"W",limit=("stone-brick",1500)); l.add(P,72,-21); l.pole(71,-20)
    l.add("electric-mining-drill",75,-9,"W"); l.add("electric-furnace",72,-9); l.hand(70,-9,"E",limit=("stone-brick",1500)); l.add(P,69,-9); l.pole(73,-11); l.save()
    l=L("morebots"); l.hand(84,25,"S",limit=("construction-robot",85)); l.raw()
    plan("s10b",'''# Stage 10b: goods, flight, camp.
from s10x
on keep repeat 10m when alert no-research do research {{KEEP}}
on arm repeat 10m when have firearm-magazine >= 20 do game --file lua/fort2.lua n=80 low=15
on hand repeat 10m when free fast-inserter >= 1 do paste fast-inserter @18,29 N ghosts
on supply repeat 10m when stands rocket-silo >= 1 do game --file lua/supply.lua robots=14 turrets=20
on dry repeat 3h when stands rocket-silo >= 1 do game --file lua/dry.lua
on wire repeat 10m when stands rocket-silo >= 1 do game --file lua/hubwire.lua
on toss repeat 10m when stands rocket-silo >= 1 do game --file lua/toss.lua keep=16
on homebots repeat 3h when free construction-robot >= 84 do carry construction-robot 10 in @54,-36 --name steel-chest
on sp repeat 30m when have speed-module >= 6 do game --file lua/modules.lua in=pumpjack item=speed-module n=2
on q1 repeat 1h when have quality-module >= 50 do game --file lua/modules.lua in=assembling-machine-2 item=quality-module n=2 box=72,20,84,32
on q2 repeat 1h when have quality-module >= 55 do game --file lua/modules.lua in=assembling-machine-2 item=quality-module n=2 box=62,34,74,46
on board repeat 10m when stands rocket-silo >= 1 do game --file lua/spider.lua board x=50 y=12
on up repeat 10m when stands rocket-silo >= 1 do game --file lua/spider.lua launch x=50 y=12 platform=swift with=spidertron
on down repeat 5m when done sail do game --file lua/spider.lua drop platform=swift over=fulgora aboard={{AB}} x=-34 y=-110 {{CAMP}}
on land repeat 3m when done sail do game --file spider.lua deploy surface=fulgora x=-34 y=-110 radius=6 label=scout
on learn repeat 5m when done scrap do game --file lua/mined.lua on=fulgora tech=recycling entity=fulgoran-ruin-vault x=-41 y=-100 r=9
[ when stands rocket-silo >= 1
  paste out/bricks.fkp @0,0 ghosts force
  paste out/morebots.fkp @0,0 ghosts force
  request @58,26 requester-chest steel-plate=20 advanced-circuit=10 stone-brick=20
  {{mk('assembling-machine-2',2)}}
  game --file spider.lua go 50,4
  request @38,-11 requester-chest iron-plate=10 copper-plate=10 steel-plate=5 electronic-circuit=300 advanced-circuit=30 engine-unit=5
  {{mk('steel-chest',42)}}
  {{mk('roboport',2)}}
  {{mk('iron-stick',150)}}
  {{mk('medium-electric-pole',80,copper_cable=40)}}
  {{mk('passive-provider-chest',26)}}
  {{mk('requester-chest',15)}}
  {{mk('assembling-machine-1',7)}}
  {{mk('assembling-machine-2',7)}}
  {{mk('pipe',200)}}
  {{mk('offshore-pump',1)}}
  when research planet-discovery-fulgora
  when have refined-concrete >= 200 and have electric-engine-unit >= 200 and have transport-belt >= 80
  paste out/fewfloor.fkp @0,0 ghosts force
  goods: game --file lua/cargo.lua on=swift list=2 from=nauvis {{add(CAMP,LATER)}}
  when research physical-projectile-damage-4 and research weapon-shooting-speed-4
  sail: game --file lua/route.lua name=swift nauvis:spidertron>0,loaded,firearm-magazine>1000 fulgora:spidertron<1,quiet>1800
  save s10a
  when arrived scout
  game --file lua/untrash.lua on=fulgora
  game --file lua/route.lua name=swift fulgora:firearm-magazine>1300,quiet>600 nauvis:quiet>600,firearm-magazine>1300
  game --file lua/spider.lua drop platform=swift over=fulgora x=-39 y=-106 spiders=0 requester-chest=1 fast-inserter=1
  at +1m
  game --file spider.lua empty x=-36 y=-108 radius=12 unit=scout
  at +1m
  game --file spider.lua empty x=-36 y=-108 radius=12 unit=scout
  at +1m
  c: paste out/fulgora_camp.fkp @0,0 ghosts force on fulgora
  at +4m
  game --file spider.lua go -54,-106 unit=scout
  at +5m
  game --file spider.lua go -36,-104 unit=scout
  at +1m
  carry logistic-robot 25 in @-26,-100 --name roboport on fulgora
  at +2m
  game --file spider.lua requests construction-robot=30 unit=scout
  game --file spider.lua trash unrequested=yes unit=scout
  game --file lua/cargo.lua pad=fulgora list=1 {{LATER}}
  scrap: paste out/fulgora_scrap.fkp @0,0 ghosts force on fulgora
  when research recycling
  save s10
  stop
]
end +6000m
''',KEEP=KEEP,CAMP=CAMP,LATER=LATER,AB=AB,add=add)
