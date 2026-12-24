local s = game.surfaces.fulgora
for _, g in pairs(s.find_entities_filtered{type = "entity-ghost"}) do if g.ghost_name:find("pipe") or g.ghost_name:find("pump") or g.ghost_name:find("rod") then
  local a = {} for _, e in pairs(s.find_entities_filtered{area = g.bounding_box}) do if e ~= g then a[#a + 1] = e.name end end
  local nets = {} for _, n in pairs(s.find_logistic_networks_by_construction_area and s.find_logistic_networks_by_construction_area(g.position, "player") or {}) do nets[#nets + 1] = n.available_construction_robots .. ":" .. n.get_item_count(g.ghost_prototype.items_to_place_this[1].name) end
  rcon.print(g.ghost_name .. " " .. g.position.x .. "," .. g.position.y .. " under it " .. table.concat(a, ",") .. " can " .. tostring(s.can_place_entity{name = g.ghost_name, position = g.position, direction = g.direction, force = "player"}) .. " nets " .. table.concat(nets, " ") .. " tile " .. s.get_tile(g.position.x, g.position.y).name) end end
