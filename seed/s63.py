"""The seed's stone field put on robots: two of its three belts gave way to provider chests under the drills, a roboport beside it, poles where the dark drills stood.  s63.py"""
from cluster import *; from g import *
g=main(); L=Layout()
A=[(-82,y) for y in (9,12,15)]+[(-75,y) for y in (9,12,15,18,21,24,27)]; B=[(-75,13),(-75,19),(-82,13)]
g.lua("local s=game.surfaces.nauvis for _,a in pairs{{{-82,8},{-81,29}},{{-75,8},{-74,29}}} do for _,e in pairs(s.find_entities_filtered{type={'transport-belt','underground-belt'},area=a}) do e.order_deconstruction('player') end end")
run(g,1)
for x,y in A: L.at('passive-provider-chest',x,y)
for x,y in B: L.at('medium-electric-pole',x,y)
L.at('roboport',-58,20,4,4); L.at('medium-electric-pole',-59,24)
print(L.paste(g)); print(autowire(g)); run(g,1)
print(g.lua("local s=game.surfaces.nauvis local N={} for k,v in pairs(defines.entity_status) do N[v]=k end local z={} for _,e in pairs(s.find_entities_filtered{name='electric-mining-drill',area={{-140,-40},{-20,60}}}) do local k=(e.mining_target and e.mining_target.name or '?')..' '..N[e.status] z[k]=(z[k] or 0)+1 end rcon.print(serpent.line(z)) rcon.print(#s.find_entities_filtered{name='entity-ghost',area={{-90,0},{-50,35}}})"))
L=Layout(); L.at('roboport',-94,13,4,4); L.at('medium-electric-pole',-90,14); print(L.paste(g)); print(autowire(g))      # the western chests stood outside the first port's area
