for _,p in pairs(game.forces.player.platforms) do local n,o={},{} for _,e in pairs(p.surface.find_entities_filtered{name="asteroid-collector"}) do
 local inv=e.get_output_inventory() for _,i in pairs(inv.get_contents()) do n[i.name]=(n[i.name] or 0)+i.count end o[e.direction]=(o[e.direction] or 0)+inv.get_item_count() end
 rcon.print(p.name.." "..game.tick.." "..serpent.line(n).." by dir "..serpent.line(o).." free "..#p.surface.find_entities_filtered{type="asteroid"}) end
