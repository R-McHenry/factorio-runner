"""bench (free): the science platform with 400 iron plates: packs an hour, what stands idle, power"""
import sys; sys.path.insert(0,'challenge/lib')
from space import *
g=Game(sys.argv[1])
g.lua("F.research_all_technologies() for _,p in pairs(F.platforms) do p.destroy(0) end"); g.run(1)
sf=g.lua("local p=F.create_space_platform{name='Orbit',planet='nauvis',starter_pack='space-platform-starter-pack'} p.apply_starter_pack() p.hub.insert{name='iron-plate',count=800} rcon.print(p.surface.name)")
b=science(); print(sf,len(b.ents),"placed",paste_on(g,sf,b,free=True)); join(g,sf); g.run(5)
def look(): return g.lua("local s=game.surfaces['"+sf+"'] local st={} for k,v in pairs(defines.entity_status) do st[v]=k end for _,e in pairs(s.find_entities_filtered{force=F}) do if e.type~='decider-combinator' and e.type~='electric-pole' then local r='' pcall(function() r=e.get_recipe().name end) rcon.print(e.name..' '..e.position.x..','..e.position.y..' '..tostring(st[e.status])..' '..r..' '..math.floor(e.energy)) end end local h=s.find_entities_filtered{name='space-platform-hub'}[1] local o='' for _,c in pairs(h.get_inventory(1).get_contents()) do o=o..c.name..'='..c.count..' ' end rcon.print(o)")
print(look()); 
for _ in range(4): g.run(900); print(g.clock(), look().split("\n")[-1])
print(look())
