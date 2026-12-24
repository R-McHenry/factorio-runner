-- the labs: status counts and which packs they lack
local st, lack, tot = {}, {}, 0
for _, l in pairs(game.surfaces.nauvis.find_entities_filtered{name = "lab"}) do tot = tot + 1
  local n = "?" for k, v in pairs(defines.entity_status) do if v == l.status then n = k end end st[n] = (st[n] or 0) + 1
  local inv = l.get_inventory(defines.inventory.lab_input)
  if game.forces.player.current_research then for _, i in pairs(game.forces.player.current_research.research_unit_ingredients) do if inv.get_item_count(i.name) == 0 then lack[i.name] = (lack[i.name] or 0) + 1 end end end end
rcon.print("labs " .. tot .. " " .. serpent.line(st) .. " lack " .. serpent.line(lack))
