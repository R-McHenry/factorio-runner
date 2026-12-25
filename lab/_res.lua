local s=game.surfaces[1] local g={}
for _,p in pairs(s.find_entities_filtered{type="resource",area={{-150,-200},{255,260}}}) do local k=p.name.." "..math.floor(p.position.x/40)*40 ..","..math.floor(p.position.y/40)*40 g[k]=(g[k] or 0)+p.amount end
for k,v in pairs(g) do if v>3000 then rcon.print(k.." "..v) end end
local d={} for _,e in pairs(s.find_entities_filtered{type="mining-drill",force="player",area={{-150,-200},{255,260}}}) do local t=e.mining_target local n="" for k,v in pairs(defines.entity_status) do if v==e.status then n=k end end local k=(t and t.name or "-").." "..n.." "..math.floor(e.position.x/40)*40 ..","..math.floor(e.position.y/40)*40 d[k]=(d[k] or 0)+1 end
rcon.print(serpent.block(d))
