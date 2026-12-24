-- every crafting machine that is not working, by recipe and status
local s = game.surfaces.nauvis local st = {} for k, v in pairs(defines.entity_status) do st[v] = k end local c = {}
for _, e in pairs(s.find_entities_filtered{type={"assembling-machine","furnace","rocket-silo","lab","mining-drill"}, force="player"}) do
  local r = e.type == "assembling-machine" and e.get_recipe() or nil local k = (r and r.name or e.name).." "..(st[e.status] or "?") c[k] = (c[k] or 0) + 1 end
local o = {} for k, v in pairs(c) do o[#o+1] = k.." "..v end table.sort(o) rcon.print(table.concat(o, "; "))
