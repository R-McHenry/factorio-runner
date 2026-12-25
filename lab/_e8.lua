local s=game.surfaces.nauvis local o={} local N={} for k,v in pairs(defines.entity_status) do N[v]=k end
for _,e in pairs(s.find_entities_filtered{type='assembling-machine',area={{60,-40},{140,0}}}) do local r=e.get_recipe() if r then local k=r.name..' '..N[e.status] o[k]=(o[k] or 0)+1 end end rcon.print(serpent.line(o))
