"""Coal for the robots (new trains are set down with coal in them): two pairs of drills round provider chests on the seed's coal field."""
from cluster import *; from g import *; import json
g=main(); P,C=stands(g)
k={tuple(p) for p in json.loads(g.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='coal',area={{10,50},{70,90}}}) do o[#o+1]={math.floor(e.position.x),math.floor(e.position.y)} end rcon.print(helpers.table_to_json(o))"))}
L=Layout(); n=0
for y in range(58,70):
    for x in range(26,62):
        cs=[(x+i,y+j) for i in range(7) for j in range(3)]
        if n<3 and not any(c in C or c in L.occ for c in cs) and sum(c in k for c in cs)>13:
            L.at('electric-mining-drill',x,y,3,3,E); L.at('electric-mining-drill',x+4,y,3,3,W); L.at('passive-provider-chest',x+3,y+1); n+=1
print(n,L.clash); lay(g,L); run(g,2,stop=False); print(have(g,'coal'))
