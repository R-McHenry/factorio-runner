-- who makes power and why not: every generator's status, the reactor, the boilers, fluid in them, the accumulators.
local s=game.surfaces.nauvis local names={} for k,v in pairs(defines.entity_status) do names[v]=k end
local g={} for _,e in pairs(s.find_entities_filtered{type={"generator","boiler","reactor","accumulator","offshore-pump"},force="player"}) do local f="" for n,c in pairs(e.get_fluid_contents()) do f=f..n end
 local k=e.name.." "..(names[e.status] or "?").." net "..tostring(e.electric_network_id).." "..f g[k]=g[k] or {n=0,at=e.position} g[k].n=g[k].n+1 end
for k,v in pairs(g) do rcon.print(v.n.." x "..k.." @"..v.at.x..","..v.at.y) end
for _,e in pairs(s.find_entities_filtered{name="nuclear-reactor"}) do rcon.print("reactor "..math.floor(e.temperature).." fuel "..serpent.line(e.get_inventory(1).get_contents())) end
local nets={} for _,p in pairs(s.find_entities_filtered{type="electric-pole"}) do local i=p.electric_network_id nets[i]=(nets[i] or 0)+1 end rcon.print("nets by poles "..serpent.line(nets))
