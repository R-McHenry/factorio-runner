-- a platform: hub stock, machines by state, ghosts, what is under way.  surface=NAME
local s = game.surfaces[ARGS.kv.surface] local h = s.find_entities_filtered{name = "space-platform-hub"}[1]
if not h then rcon.print("no hub") return end
local st = {} for k, v in pairs(defines.entity_status) do st[v] = k end
local o = {string.format("t %.2fh hub:", game.tick / 216000)}
for _, i in pairs(h.get_inventory(defines.inventory.hub_main).get_contents()) do o[#o+1] = i.name .. "=" .. i.count end
o[#o+1] = "\nloc " .. (h.surface.platform.space_location and h.surface.platform.space_location.name or "flying") .. " speed " .. h.surface.platform.speed .. " health " .. h.health .. "\nghosts " .. #s.find_entities_filtered{type = "entity-ghost"} .. " tiles " .. #s.find_entities_filtered{type = "tile-ghost"} .. "\n"
for _, e in pairs(s.find_entities_filtered{force = "player"}) do if e.status and e.type ~= "solar-panel" and e.type ~= "transport-belt" and e.type ~= "electric-pole" and e.type ~= "space-platform-hub" then
  local c = {} for i = 1, 6 do local ok, v = pcall(e.get_inventory, i) if ok and v then for _, x in pairs(v.get_contents()) do c[#c+1] = x.name .. "=" .. x.count end end end
  local r = "" if e.type == "assembling-machine" then local q = e.get_recipe() r = q and q.name or "-" end
  o[#o+1] = e.name .. " " .. math.floor(e.position.x) .. "," .. math.floor(e.position.y) .. " " .. r .. " " .. (st[e.status] or "?") .. " " .. table.concat(c, " ") .. "\n" end end
rcon.print(table.concat(o, " "))
