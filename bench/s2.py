"""bench (free items, real robots and rockets): the silo and the landing pad on Nauvis, the starter pack up, the platform's ghosts filled by rockets, packs down"""
import sys, importlib; sys.path.insert(0,'challenge/lib'); sys.path.insert(0,'challenge')
from space import *; s26=importlib.import_module('26_silo')
g=Game(sys.argv[1]); g.studies=False
g.lua("F.research_all_technologies() S.create_entity{name='electric-energy-interface',position={-20,-2},force=F}"); b=BP()
c=[(8,11),(12,7),(13,-1),(20,-6),(29,-6),(29,2),(29,11),(29,20)]; ids=poles(b,[p for p in c[1:]]+[(-18,2)]); g.paste(b,free=True)
g.lua("local w=defines.wire_connector_id.pole_copper local f=function(x,y) return S.find_entity('medium-electric-pole',{x+.5,y+.5}).get_wire_connector(w,true) end "+" ".join(f"f({p[0]},{p[1]}).connect_to(f({q[0]},{q[1]}))" for p,q in zip(c,c[1:])))
g.lua("S.create_entity{name='electric-energy-interface',position={16,2},force=F}")
g.paste(s26.silo(),free=True); g.paste(s26.pad(),free=True)
g.lua("local c=S.create_entity{name='infinity-chest',position={10.5,2.5},force=F} for i,n in pairs{'processing-unit','low-density-structure','rocket-fuel'} do for _,s in pairs(S.find_entities_filtered{name='storage-chest'}) do s.insert{name=n,count=200} end end for i,n in pairs{['space-platform-starter-pack']=1,['space-platform-foundation']=120,crusher=1,['asteroid-collector']=1,['assembling-machine-1']=1,['iron-plate']=2000} do S.find_entities_filtered{name='storage-chest'}[1].insert{name=i,count=n} end")
print(g.lua("local p=F.create_space_platform{name='Orbit',planet='nauvis',starter_pack='space-platform-starter-pack'} rcon.print(p.state..' '..tostring(p.surface and p.surface.name))"))
def orbit():
    return g.lua("""for _,p in pairs(F.platforms) do local s=p.surface local h='' local a,b={},{} if p.hub and p.hub.valid then for _,c in pairs(p.hub.get_inventory(1).get_contents()) do h=h..c.name..'='..c.count..' ' end for _,e in pairs(s.find_entities_filtered{type={'entity-ghost','tile-ghost'}}) do a[e.ghost_name]=(a[e.ghost_name] or 0)+1 end end rcon.print(p.name..' state '..p.state..' hub '..h..' ghosts '..serpent.line(a)) end
local st={} for k,v in pairs(defines.rocket_silo_status) do st[v]=k end local z={} for k,v in pairs(defines.entity_status) do z[v]=k end for _,e in pairs(S.find_entities_filtered{name='rocket-silo'}) do rcon.print('silo '..st[e.rocket_silo_status]..' '..z[e.status]..' parts '..e.rocket_parts..' launched '..F.rockets_launched..' en '..math.floor(e.energy/1e6)) end""")
import time
for i in range(12):
    g.run(60); r=orbit(); print(g.clock(), r, flush=True)
    if 'space-platform-hub' in r or 'foundation' in r.split('silo')[0]: break
