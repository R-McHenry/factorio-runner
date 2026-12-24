"""Stage 7b: iron from the east field (1.9 million at 275..306, -67..-40): sixteen drills, each into an electric furnace, and a belt home."""
from gen import *
P="passive-provider-chest"; F="fast-inserter"
B="big-electric-pole"
if __name__=="__main__":
    l=L("eastline")
    for x,y in ((97,-20),(106,-66),(154,-66),(202,-66),(250,-66),(97,30)): l.add("roboport",x,y)
    for x,y in ((55,-14),(86,-18),(108,-40),(112,-66),(143,-66),(159,-66),(190,-66),(207,-66),(238,-66),(255,-66),(276,-60),(90,12),(91,30)): l.pole(x,y,B)
    for x,y in ((93,-18),(110,-66),(157,-66),(205,-66),(253,-66),(94,30)): l.pole(x,y)
    l.save()
    l=L("eastbelt"); l.belt((303,-57),(105,-57)); l.belt((104,-57),(104,80)); l.belt((104,81),(2,81)); l.belt((1,81),(1,81)) if False else l.add("transport-belt",1,81,"N"); l.save()
    l=L("eastmine2")
    for x0 in (278,285,292,299):
        for x in (x0+1,x0+4):
            l.add("electric-mining-drill",x,-63,"S"); l.add("electric-furnace",x,-60); l.hand(x,-58,"N")
            l.add("electric-mining-drill",x,-51,"N"); l.add("electric-furnace",x,-54); l.hand(x,-56,"S")
        if x0<299: l.pole(x0+6,-61); l.pole(x0+6,-53)
    for p in ((302,-58),(304,-65),(304,-49)): l.pole(*p)      # the last column: x=305 is out of the port's reach
    l.pole(277,-61); l.pole(277,-53); l.save()
    l=L("cable2"); l.hand(-12,29,"S",kind=F,limit=("copper-cable",1000)); l.add(P,-12,28); l.save()
    plan("s07b",'''# Stage 7b: iron from the east field, before the home field gives out.
from s07
on keep repeat 1m when alert no-research do research worker-robots-speed-2 modules quality-module rocket-silo
on acid repeat 20m when free sulfur >= 200 do carry sulfur 200 in @42,-28
[
  paste out/cable2.fkp @0,0 ghosts
  {{mk('iron-stick',110)}}
  {{mk('big-electric-pole',13)}}
  {{mk('roboport',4)}}
  {{mk('electric-furnace',16)}}
  p: paste out/eastline.fkp @0,0 ghosts force
  {{mk('electric-mining-drill',16)}}
  {{mk('transport-belt',450)}}
  b: paste out/eastbelt.fkp @0,0 ghosts force
  {{mk('roboport',2)}}
  {{again('fast-inserter',30)}}
  when built p
  m: paste out/eastmine2.fkp @0,0 ghosts force
  when built m and built b
  save s07b
  stop
]
end +300m
''')
