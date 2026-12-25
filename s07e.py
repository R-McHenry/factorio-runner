"""Stage 7e: sun. The kit's reactor has no more fuel to come (no uranium within 560 cells), 62 cells at 13 h, five an hour: 240 panels north of the iron line
carry the day, the reactor the night."""
from gen import *
if __name__=="__main__":
    l=L("solar"); 
    for i in range(6):
        for j in range(5):
            x,y=86+9*i,-117+9*j; l.pole(x,y)
            for a in (-3,0,3):
                for b in (-3,0,3):
                    if a or b: l.add("solar-panel",x+a,y+b)
    l.pole(113,-73); l.save()
    l=L("batt"); l.hand(42,-10,"N",limit=("battery",400)); l.raw()      # the battery maker fed only its neighbour
    plan("s07e",'''# Stage 7e: 240 solar panels.
from s07d
on arm repeat 3m when free firearm-magazine >= 1 do game --file lua/fort.lua n=80 low=40
on keep repeat 1m when alert no-research do research quality-module rocket-silo electric-energy-accumulators solar-energy research-speed-1 research-speed-2 advanced-material-processing-2 modules
on hand repeat 5m when free fast-inserter >= 1 do paste fast-inserter @18,29 N ghosts
on acid repeat 20m when free sulfur >= 200 do carry sulfur 200 in @42,-28
on acid2 repeat 3h when free iron-plate >= 200 do carry iron-plate 200 in @42,-29
[
  paste out/batt.fkp @0,0 ghosts
  when research solar-energy
  {{mk('iron-stick',132,hand='fast-inserter')}}
  {{mk('medium-electric-pole',32,hand='fast-inserter',copper_cable=40)}}
  paste out/solar.fkp @0,0 ghosts force
  {{mk('solar-panel',240,stop=40,hand='fast-inserter').replace('when have','when stands')}}
  at +30m
  save s07e
  stop
]
end +6000m
''')
