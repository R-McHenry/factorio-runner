"""Stage 11: recycling is known. Home makes the recyclers and the quality modules; the ship carries them to Fulgora, where the scrap works start
(quality modules in the first recyclers), then plates of holmium, electromagnetic packs, a silo; its first rocket brings the spidertron back up."""
from gen import *
KEEP=" ".join(re.search(r'KEEP="([^"]+)"',open(H+"/s10.py").read()).group(1).split()) if 0 else None
import re
KEEP=re.search(r'KEEP="([^"]+)"',open(H+"/s10.py").read()).group(1)+" recycling logistics-3 electromagnetic-plant holmium-processing electromagnetic-science-pack"
NEW="recycler=19 quality-module=56 efficiency-module=100 boiler=2 steam-engine=4 accumulator=26 chemical-plant=4 assembling-machine-2=8 fast-inserter=62 requester-chest=20 passive-provider-chest=34 medium-electric-pole=60 pipe=100 refined-concrete=200 electric-engine-unit=200 electric-mining-drill=14 transport-belt=75 construction-robot=20 offshore-pump=1"
if __name__=="__main__":
    plan("s11",'''# Stage 11: Fulgora at work, quality modules in its recyclers, the spidertron back on the ship.
from s10
on arm repeat 10m when have firearm-magazine >= 20 do game --file lua/fort2.lua n=80 low=15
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
on mq repeat 5m when done pq do game --file lua/modules.lua on=fulgora in=recycler item=quality-module n=4 box=-54,-108,-28,-96
on me repeat 5m when done pq do game --file lua/modules.lua on=fulgora in=electric-mining-drill item=efficiency-module n=3
on mr repeat 5m when done pq do game --file lua/modules.lua on=fulgora in=recycler item=efficiency-module n=3 box=-72,-108,-55,-96
on f1 repeat 5m when done pq do game --file lua/flag.lua on=fulgora need=rocket-silo:1 from=scout label=silo-ready
on back repeat 5m when done si do game --file lua/spider.lua board surface=fulgora x=-29 y=-87
on back2 repeat 5m when done si do game --file lua/spider.lua launch surface=fulgora x=-29 y=-87 platform=swift with=spidertron
[
  game --file lua/route.lua name=swift nauvis:quiet>600,firearm-magazine>600 fulgora:quiet>300
  {{mk('recycler',24,hand='fast-inserter')}}
  {{mk('efficiency-module',100,hand='fast-inserter')}}
  {{mk('boiler',2,hand='fast-inserter')}}
  {{mk('steam-engine',4,hand='fast-inserter')}}
  {{mk('accumulator',26,hand='fast-inserter')}}
  {{mk('chemical-plant',4,hand='fast-inserter')}}
  {{mk('requester-chest',20,hand='fast-inserter')}}
  {{mk('passive-provider-chest',34,hand='fast-inserter')}}
  {{mk('fast-inserter',62,hand='fast-inserter')}}
  {{mk('iron-stick',240,hand='fast-inserter')}}
  {{mk('medium-electric-pole',60,hand='fast-inserter',copper_cable=40)}}
  {{mk('assembling-machine-1',8,hand='fast-inserter')}}
  {{mk('assembling-machine-2',8,hand='fast-inserter')}}
  when have quality-module >= 40
  game --file lua/cargo.lua on=swift list=2 from=nauvis {{NEW}}
  game --file lua/cargo.lua pad=fulgora list=1 {{NEW}}
  pq: paste out/fulgora_works.fkp @0,0 ghosts force on fulgora
  paste out/fulgora_steam.fkp @0,0 ghosts force on fulgora
  paste out/fulgora_accu.fkp @0,0 ghosts force on fulgora
  at +3h
  save s11a
  when arrived silo-ready
  si: paste out/fulgora_silo.fkp @0,0 ghosts force on fulgora
  at +10m
  game --file spider.lua go -36,-94 unit=silo-ready
  recipe @-37,-93 assembling-machine-2 accumulator
  game --file lua/cargo.lua on=swift list=3 from=fulgora electromagnetic-science-pack=1000 holmium-plate=200
  game --file lua/cargo.lua pad=nauvis list=2 electromagnetic-science-pack=2000 holmium-plate=400
  save s11
  stop
]
end +600m
''',KEEP=KEEP,NEW=NEW)
