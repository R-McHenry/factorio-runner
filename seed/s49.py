"""For the rocket: solid fuel and rocket fuel from the seed's spare light oil (tank at (29,-32)), concrete at the seed's water row.  The requester chest is the military labs'."""
from cluster import *; from g import *; import sys
g=main(); P,C=stands(g); L=Layout()
for y in (-34,-35): L.at('pipe',28,y)
for x in range(27,34): L.at('pipe',x,-36)
L.at('chemical-plant',27,-39,3,3,d=S,recipe='solid-fuel-from-light-oil'); L.at('inserter',30,-38,d=W)
L.at('assembling-machine-2',31,-39,3,3,d=S,recipe='rocket-fuel'); L.at('inserter',34,-38,d=W); L.at('passive-provider-chest',35,-38); L.at('medium-electric-pole',30,-37)
L.at('medium-electric-pole',35,-37)
for x in (28,34): L.at('assembling-machine-2',x,-22,3,3,recipe='concrete'); L.at('inserter',x+1,-19,d=N); L.at('passive-provider-chest',x+1,-18)
L.at('inserter',31,-21,d=E); L.at('inserter',33,-21,d=W); L.at('medium-electric-pole',32,-20)
L.at('requester-chest',32,-21,request_filters=dict(sections=[dict(index=1,filters=[dict(index=1,name='iron-ore',quality='normal',comparator='=',count=20),dict(index=2,name='stone-brick',quality='normal',comparator='=',count=100)])]))
print('on',[c for c in L.occ if c in C],L.clash,L.bill())
print(g.lua("for _,x in pairs{29,35} do local e=game.surfaces.nauvis.find_entities_filtered{position={x+.5,-22.5}}[1] rcon.print(x..' '..(e and e.name or 'none')) end"))
if 'go' in sys.argv:
    print(g.lua("local e=game.surfaces.nauvis.find_entities_filtered{name='requester-chest',position={8.5,50.5}}[1] if e then e.order_deconstruction('player') rcon.print('lab chest up') end")); print(L.paste(g))
