"""Stage 10: the ship Swift, and Fulgora: the kit's spidertron rides there, builds the camp, takes the vault down (that teaches recycling)."""
from gen import *
from ship import swift
KEEP="quality-module logistic-system construction-robotics gun-turret efficiency-module military military-2 stone-wall military-science-pack productivity-module physical-projectile-damage-1 weapon-shooting-speed-1 physical-projectile-damage-2 weapon-shooting-speed-2 physical-projectile-damage-3 weapon-shooting-speed-3 physical-projectile-damage-4 weapon-shooting-speed-4 space-platform-thruster logistics-2 railway planet-discovery-fulgora production-science-pack utility-science-pack physical-projectile-damage-3 weapon-shooting-speed-3 physical-projectile-damage-4 weapon-shooting-speed-4 worker-robots-storage-1 landfill planet-discovery-gleba research-speed-3 research-speed-4 quality-module-2 physical-projectile-damage-5 weapon-shooting-speed-5 automation-3 planet-discovery-vulcanus logistics-3 worker-robots-speed-3 worker-robots-storage-2 mining-productivity-1 mining-productivity-2 inserter-capacity-bonus-1 inserter-capacity-bonus-2"
CAMP="construction-robot=50 cargo-landing-pad=1 roboport=2 accumulator=39 lightning-rod=11 medium-electric-pole=50 logistic-robot=30 storage-chest=8"
AB=",".join(w.replace("=",":") for w in CAMP.split())+",spidertron:1"
LATER="construction-robot=20 medium-electric-pole=15 electric-mining-drill=14 transport-belt=75 fast-inserter=55 passive-provider-chest=26 requester-chest=15 assembling-machine-2=7 chemical-plant=3 pipe=200 offshore-pump=1 refined-concrete=200 electric-engine-unit=200"
if __name__=="__main__":
    s=swift("swift",rounds=1500)
    def add(a,b):
        d={}
        for w in (a+" "+b).split(): k,v=w.split("="); d[k]=d.get(k,0)+int(v)
        return " ".join(f"{k}={v}" for k,v in d.items())
    l=L("taps2")      # the iron taps leave the belt to the circuits behind them once 4,000 plates lie in store
    for x in (-12,-11,-10,-8,-7,-6): l.hand(x,41,"N",kind="fast-inserter",limit=("iron-plate",2500))
    l.raw()
    # the reactor had stood still since about 17 h: fifty spent cells filled its slot for them
    # the home stone drill ran dry; walls for military packs need bricks. And repair packs: builders then mend turrets by themselves
    l=L("stone4"); l.add("passive-provider-chest",70,-15)
    for x,y,d in ((68,-15,"E"),(72,-15,"W"),(70,-17,"S"),(70,-13,"N")): l.add("electric-mining-drill",x,y,d)
    l.pole(68,-17); l.pole(62,-15); l.save()
    l=L("repair"); l.hand(24,27,"S",limit=("repair-pack",150)); l.raw()
    l=L("fewfloor"); l.hand(91,28,"W",limit=("space-platform-foundation",20)); l.raw()
    l=L("homeguard6")
    for x,y,n in ((262,-77,3),(290,-79,3),(314,-70,2),(296,-42,3),(262,-42,2)):
        for i in range(n):
            for j in range(2): l.add("gun-turret",x+3*i,y+3*j,"N")
    l.raw()
    l=L("spent"); l.hand(-15,-12,"E",only=["depleted-uranium-fuel-cell"]); l.add("steel-chest",-16,-12); l.raw()
    l=L("depoteast2"); l.hand(203,-63,"W",only=["firearm-magazine","gun-turret","transport-belt","big-electric-pole","medium-electric-pole"]); l.raw()
    l=L("eastfix"); l.add("roboport",154,-66); l.raw()
    plan("s10",'''# Stage 10: the ship, and Fulgora.
from s09
on keep repeat 10m when alert no-research do research {{KEEP}}
on arm repeat 10m when have firearm-magazine >= 20 do game --file lua/fort2.lua n=80 low=15
on hand repeat 10m when free fast-inserter >= 1 do paste fast-inserter @18,29 N ghosts
on west repeat 2h when free firearm-magazine >= 300 do carry firearm-magazine 200 in @-105,139 --name steel-chest
on west2 repeat 4h when free gun-turret >= 6 do carry gun-turret 5 in @-105,139 --name steel-chest
on west3 repeat 4h when free construction-robot >= 6 do carry construction-robot 5 in @-105,139 --name steel-chest
on wire repeat 10m when stands rocket-silo >= 1 do game --file lua/hubwire.lua
on toss repeat 10m when stands rocket-silo >= 1 do game --file lua/toss.lua keep=16
on east1 repeat 6h when free firearm-magazine >= 500 do carry firearm-magazine 200 in @136,-63 --name steel-chest
on east2 repeat 4h when free gun-turret >= 6 do carry gun-turret 4 in @136,-63 --name steel-chest
on east3 repeat 4h when free construction-robot >= 6 do carry construction-robot 4 in @136,-63 --name steel-chest
on sp repeat 30m when have speed-module >= 6 do game --file lua/modules.lua in=pumpjack item=speed-module n=2
on q1 repeat 1h when have quality-module >= 50 do game --file lua/modules.lua in=assembling-machine-2 item=quality-module n=2 box=72,20,84,32
on q2 repeat 1h when have quality-module >= 55 do game --file lua/modules.lua in=assembling-machine-2 item=quality-module n=2 box=62,34,74,46
on board repeat 10m when done ship do game --file lua/spider.lua board x=50 y=12
on up repeat 10m when done ship do game --file lua/spider.lua launch x=50 y=12 platform=swift with=spidertron
on down repeat 5m when done sail do game --file lua/spider.lua drop platform=swift over=fulgora aboard={{AB}} x=-34 y=-110 {{CAMP}}
on land repeat 3m when done sail do game --file spider.lua deploy surface=fulgora x=-34 y=-110 radius=6 label=scout
on learn repeat 5m when done scrap do game --file lua/mined.lua on=fulgora tech=recycling entity=fulgoran-ruin-vault x=-41 y=-100 r=9
[
  # the big pole at 190,-66 was lost and with it the iron mine's power: the middle port stands again till home's builders have set a new one
  {{mk('big-electric-pole',8)}}
  paste out/depoteast2.fkp @0,0 ghosts force
  paste out/eastfix.fkp @0,0 ghosts force
  carry big-electric-pole 4 in @136,-63 --name steel-chest
  at +8m
  decon 152,-68,155,-65
  when research space-platform-thruster
  {{mk('solar-panel',10)}}
  {{mk('thruster',1)}}
  {{mk('asteroid-collector',2)}}
  {{mk('crusher',3)}}
  {{mk('chemical-plant',6)}}
  {{mk('electric-furnace',2)}}
  {{mk('long-handed-inserter',4)}}
  {{mk('passive-provider-chest',6)}}
  {{mk('pipe',10)}}
  {{mk('construction-robot',15)}}
  carry construction-robot 15 in @-105,139 --name steel-chest
  {{mk('medium-electric-pole',15,copper_cable=40)}}
  carry medium-electric-pole 15 in @-105,139 --name steel-chest
  {{mk('space-platform-starter-pack',1)}}
  carry gun-turret 25 in @-105,139 --name steel-chest
  {{mk('space-platform-foundation',265)}}
  game --file platform.lua create name=swift
  when used space-platform-starter-pack >= 2
  at +2m
  ship: paste out/swift.fkp @0,0 ghosts on platform-2
  {{s.coll_line("swift")}}
  game --file lua/cargo.lua on=swift list=1 from=nauvis firearm-magazine=400
  game --file spider.lua go 50,4
]
[ when stands rocket-silo >= 1
  paste out/join.fkp @0,0 ghosts
  decon -12,41,-7,41
  request @28,8 requester-chest automation-science-pack=12 logistic-science-pack=12 chemical-science-pack=12 space-science-pack=12 military-science-pack=12 utility-science-pack=12 production-science-pack=12
  paste out/spent.fkp @0,0 ghosts force
  paste out/stone4.fkp @0,0 ghosts force
  {{swap(28,28,"W","assembling-machine-2","repair-pack",kind="fast-inserter")}}
  paste out/repair.fkp @0,0 ghosts force
]
[ when done ship
  {{mk('accumulator',39)}}
  {{mk('lightning-rod',11)}}
  {{mk('cargo-landing-pad',1)}}
  {{mk('construction-robot',70)}}
  {{mk('logistic-robot',30)}}
  {{mk('storage-chest',8)}}
  {{mk('roboport',2)}}
  {{mk('iron-stick',328)}}
  {{mk('medium-electric-pole',80,copper_cable=40)}}
  {{mk('electric-mining-drill',14)}}
  {{mk('fast-inserter',60)}}
  {{mk('passive-provider-chest',26)}}
  {{mk('requester-chest',15)}}
  {{mk('assembling-machine-1',7)}}
  {{mk('assembling-machine-2',7)}}
  {{mk('pipe',200)}}
  {{mk('offshore-pump',1)}}
  when research planet-discovery-fulgora
  when have refined-concrete >= 200 and have electric-engine-unit >= 200 and have transport-belt >= 80
  paste out/homeguard6.fkp @0,0 ghosts force
  paste out/fewfloor.fkp @0,0 ghosts force
  goods: game --file lua/cargo.lua on=swift list=2 from=nauvis {{add(CAMP,LATER)}}
  when research physical-projectile-damage-4 and research weapon-shooting-speed-4
  sail: game --file lua/route.lua name=swift nauvis:spidertron>0,loaded,firearm-magazine>1000 fulgora:spidertron<1,quiet>1800
  save s10a
  when arrived scout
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
end +600m
''',s=s,KEEP=KEEP,CAMP=CAMP,LATER=LATER,AB=AB,add=add)
