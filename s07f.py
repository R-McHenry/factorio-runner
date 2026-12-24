"""Stage 7f: the spidertron hunts the nests round home and the west mine (lua/hunt.lua), after biters ate a third of the home base at 18 h."""
from gen import *
if __name__=="__main__":
    plan("s07f",'''# Stage 7f: the nests round home taken by the spidertron's turrets.
from s07e
on arm repeat 3m when free firearm-magazine >= 1 do game --file lua/fort.lua n=80 low=40
on keep repeat 1m when alert no-research do research repair-pack quality-module rocket-silo electric-energy-accumulators solar-energy research-speed-1 research-speed-2 advanced-material-processing-2 modules
on hand repeat 5m when free fast-inserter >= 1 do paste fast-inserter @18,29 N ghosts
on acid repeat 20m when free sulfur >= 200 do carry sulfur 200 in @42,-28
on acid2 repeat 3h when free iron-plate >= 200 do carry iron-plate 200 in @42,-29
on hunt repeat 15s when done go do game --file lua/hunt.lua on=nauvis unit=kit-spider home=14,4 at=-40,40 r=330 n=20 free=60 done=hunter
[
  research repair-pack
  {{mk('gun-turret',34,hand='fast-inserter')}}
  game --file spider.lua requests construction-robot=20 gun-turret=26 firearm-magazine=500 repair-pack=20 unit=kit-spider
  {{mk('firearm-magazine',900,hand='fast-inserter')}}
  {{mk('repair-pack',60,hand='fast-inserter')}}
  go: game --file spider.lua state unit=kit-spider
  {{mk('gun-turret',50,stop=60,hand='fast-inserter')}}
  {{mk('firearm-magazine',901,hand='fast-inserter')}}
  {{mk('construction-robot',20,hand='fast-inserter')}}
  {{mk('gun-turret',51,stop=60,hand='fast-inserter')}}
  {{mk('firearm-magazine',902,hand='fast-inserter')}}
  when arrived hunter
  save s07f
  stop
]
end +60h
''')
