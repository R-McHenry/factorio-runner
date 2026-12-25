"""Stage 11b: s11 cut in two flights (oil keeps red circuits short): recyclers, their modules and power first, then the works.
s11x is s11 saved by hand at 53.9 h, with productivity modules along the oil chain (see NOTES)."""
from gen import *
import re
KEEP=re.search(r'KEEP="([^"]+)"',open(H+"/s10.py").read()).group(1)+" recycling logistics-3 electromagnetic-plant holmium-processing electromagnetic-science-pack"
A="recycler=19 quality-module=56 efficiency-module=45 boiler=2 steam-engine=4 accumulator=26 pipe=20 medium-electric-pole=6"
B="chemical-plant=4 assembling-machine-2=8 fast-inserter=62 requester-chest=20 passive-provider-chest=34 medium-electric-pole=60 pipe=100 refined-concrete=200 electric-engine-unit=200 offshore-pump=1"
if __name__=="__main__":
    plan("s11b",'''# Stage 11b: two flights: recyclers, modules and power first, the works after.
from s11x
on arm repeat 10m when have firearm-magazine >= 20 do game --file lua/fort2.lua n=80 low=15
on keep repeat 10m when alert no-research do research {{KEEP}}
on auto repeat 30m when stands rocket-silo >= 1 do game --file lua/autosilo.lua
on hand repeat 10m when free fast-inserter >= 1 do paste fast-inserter @18,29 N ghosts
on supply repeat 15m when stands rocket-silo >= 1 do game --file lua/supply.lua robots=14
on dry repeat 3h when stands rocket-silo >= 1 do game --file lua/dry.lua
on bots repeat 20m when stands rocket-silo >= 1 do game --file lua/botfeed.lua n=80
on wire repeat 10m when stands rocket-silo >= 1 do game --file lua/hubwire.lua
on toss repeat 10m when stands rocket-silo >= 1 do game --file lua/toss.lua keep=16
on mq repeat 5m when done go1 do game --file lua/modules.lua on=fulgora in=recycler item=quality-module n=4 box=-54,-108,-28,-96
on me repeat 5m when done go1 do game --file lua/modules.lua on=fulgora in=electric-mining-drill item=efficiency-module n=3
on mr repeat 5m when done go1 do game --file lua/modules.lua on=fulgora in=recycler item=efficiency-module n=3 box=-72,-108,-55,-96
on f0 repeat 1m when done go1 do game --file lua/flag.lua on=fulgora need=recycler:10,steam-engine:4 from=scout label=scrapping
on f1 repeat 5m when done si0 do game --file lua/flag.lua on=fulgora need=rocket-silo:1 from=scrapping label=silo-ready
on back repeat 5m when done si do game --file lua/spider.lua board surface=fulgora x=-29 y=-87
on back2 repeat 5m when done si do game --file lua/spider.lua launch surface=fulgora x=-29 y=-87 platform=swift with=spidertron
[
  {{mk('recycler',24,hand='fast-inserter').replace('recycler >= 24','recycler >= 19')}}
  {{mk('boiler',2,hand='fast-inserter')}}
  {{mk('steam-engine',4,hand='fast-inserter')}}
  {{mk('accumulator',26,hand='fast-inserter')}}
  when have quality-module >= 50
  game --file lua/cargo.lua on=swift list=2 from=nauvis {{A}}
  game --file lua/cargo.lua pad=fulgora list=1 {{A}}
  at +1m
  go1: game --file lua/route.lua name=swift nauvis:loaded,firearm-magazine>1050 fulgora:time>100
  paste out/fulgora_steam.fkp @0,0 ghosts force on fulgora
  paste out/fulgora_accu.fkp @0,0 ghosts force on fulgora
  {{mk('chemical-plant',4,hand='fast-inserter')}}
  {{mk('requester-chest',20,hand='fast-inserter')}}
  {{mk('passive-provider-chest',34,hand='fast-inserter')}}
  {{mk('fast-inserter',62,hand='fast-inserter')}}
  {{mk('iron-stick',240,hand='fast-inserter')}}
  {{mk('medium-electric-pole',60,hand='fast-inserter',copper_cable=40)}}
  {{mk('assembling-machine-1',8,hand='fast-inserter')}}
  {{mk('assembling-machine-2',8,hand='fast-inserter')}}
  when arrived scrapping
  game --file lua/cargo.lua on=swift list=2 from=nauvis {{B}}
  si0: game --file lua/cargo.lua pad=fulgora list=1 {{B}}
  pq: paste out/fulgora_works.fkp @0,0 ghosts force on fulgora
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
end +6000m
''',KEEP=KEEP,A=A,B=B)
