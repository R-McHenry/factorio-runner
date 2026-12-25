"""Stage 7d: the west mine doubled, a second row south of the first (belt y=230, side-loaded onto the first at -384,214): about 16 plates a second, a full yellow belt."""
from gen import *
if __name__=="__main__":
    l=L("westmine2"); Y=230
    for x0 in (-413,-406,-399,-392):
        for x in (x0+1,x0+4):
            l.add("electric-mining-drill",x,Y-6,"S"); l.add("electric-furnace",x,Y-3); l.hand(x,Y-1,"N")
            l.add("electric-mining-drill",x,Y+6,"N"); l.add("electric-furnace",x,Y+3); l.hand(x,Y+1,"S")
        l.pole(x0+6,Y-4); l.pole(x0+6,Y+4)
    l.pole(-414,Y-4); l.pole(-414,Y+4); l.belt((-412,Y),(-385,Y)); l.belt((-384,Y),(-384,215)); l.save()
    plan("s07d",'''# Stage 7d: the west mine doubled.
from s07c
on arm repeat 3m when free firearm-magazine >= 1 do game --file lua/fort.lua n=80 low=40
on hand repeat 5m when free fast-inserter >= 1 do paste fast-inserter @18,29 N ghosts
on acid repeat 20m when free sulfur >= 200 do carry sulfur 200 in @42,-28
on acid2 repeat 3h when free iron-plate >= 200 do carry iron-plate 200 in @42,-29
[
  {{mk('electric-mining-drill',16,hand='fast-inserter')}}
  {{mk('electric-furnace',17,hand='fast-inserter')}}
  {{mk('inserter',17,hand='fast-inserter')}}
  {{mk('transport-belt',50,hand='fast-inserter')}}
  {{mk('iron-stick',48,hand='fast-inserter')}}
  {{mk('medium-electric-pole',11,hand='fast-inserter',copper_cable=40)}}
  m: paste out/westmine2.fkp @0,0 ghosts force
  when built m
  save s07d
  stop
]
end +6000m
''')
