for _, p in pairs(game.forces.player.platforms) do local s = p.surface
 for _, c in pairs{{-7,8},{-4,8},{-1,8},{-1,11},{-1,12},{3,8},{-6,8},{-8,8}} do
  local t = s.get_tile(c[1], c[2]) local es = {} for _, e in pairs(s.find_entities_filtered{area = {{c[1] + .1, c[2] + .1}, {c[1] + .9, c[2] + .9}}}) do es[#es + 1] = e.name .. (e.name:find("ghost") and "(" .. e.ghost_name .. ")" or "") end
  rcon.print(c[1] .. "," .. c[2] .. " " .. t.name .. " " .. table.concat(es, ",") .. " placeable " .. tostring(s.can_place_entity{name = "tile-ghost", inner_name = "space-platform-foundation", position = {c[1] + .5, c[2] + .5}, force = "player"})) end
 rcon.print("scheduled for deletion " .. tostring(p.scheduled_for_deletion) .. " damaged tiles " .. #(p.damaged_tiles or {})) 
end
