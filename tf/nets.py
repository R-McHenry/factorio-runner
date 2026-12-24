"""the power nets by size and place, and what has no power: python tf/nets.py"""
from bp import *
print(lua("""local nets={} for _,e in pairs(S.find_entities_filtered{type='electric-pole',force=F}) do local k=e.electric_network_id local t=nets[k] or {n=0,p={}} t.n=t.n+1 t.p[#t.p+1]=math.floor(e.position.x)..','..math.floor(e.position.y) nets[k]=t end for k,t in pairs(nets) do P('net',k,t.n,'poles',table.concat(t.p,' '):sub(1,200)) end
local d={} for _,e in pairs(S.find_entities_filtered{type={'inserter','mining-drill','assembling-machine','lab','furnace','roboport'},force=F}) do if e.status==defines.entity_status.no_power then d[#d+1]=e.name..' '..e.position.x..','..e.position.y end end P('dark',#d,table.concat(d,'; '):sub(1,1500))"""))
