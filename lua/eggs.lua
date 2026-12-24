-- where every pentapod egg lies, and the breeder's insides
local o={} for _,q in pairs(game.surfaces.gleba.find_entities_filtered{force={"player","neutral"}}) do
 if q.type=="item-entity" then if q.stack.name=="pentapod-egg" then o[#o+1]="ground" end
 elseif q.type=="inserter" then if q.held_stack.valid_for_read and q.held_stack.name=="pentapod-egg" then o[#o+1]="hand "..math.floor(q.position.x)..","..math.floor(q.position.y) end
 else for i=1,q.get_max_inventory_index() do local v=q.get_inventory(i) local n=v and v.get_item_count("pentapod-egg") or 0 if n>0 then o[#o+1]=q.name.." "..math.floor(q.position.x)..","..math.floor(q.position.y).." "..i..":"..n end end
  if q.type=="transport-belt" then for i=1,2 do local n=q.get_transport_line(i).get_item_count("pentapod-egg") if n>0 then o[#o+1]="belt" end end end end end
local r="" for _,q in pairs(game.surfaces.gleba.find_entities_filtered{name="biochamber"}) do if q.get_recipe() and q.get_recipe().name=="pentapod-egg" then for i=1,q.get_max_inventory_index() do local v=q.get_inventory(i) if v and #v>0 then for _,c in pairs(v.get_contents()) do r=r.." "..i..c.name.."="..c.count end end end r=r.." made "..q.products_finished.." p "..math.floor(q.crafting_progress*100) end end
rcon.print(table.concat(o,"; ").." |"..r)
