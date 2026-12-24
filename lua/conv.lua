-- The two refineries go over to advanced processing once every pipe and plant of the silo works stands (a player's hand on the recipe).
local s=game.surfaces.nauvis local n=0 for _,g in pairs(s.find_entities_filtered{name="entity-ghost",area={{-14,-60},{64,-3}}}) do local t=g.ghost_name if t=="pipe" or t=="pipe-to-ground" or t=="chemical-plant" or t=="offshore-pump" then n=n+1 end end
local d=0 if n==0 and s.count_entities_filtered{name="chemical-plant",area={{36,-32},{64,-12}}}>=5 then for _,e in pairs(s.find_entities_filtered{name="oil-refinery"}) do local r=e.get_recipe() if r and r.name=="basic-oil-processing" then e.set_recipe("advanced-oil-processing") d=d+1 end end end
rcon.print("V ghosts "..n.." turned "..d)
