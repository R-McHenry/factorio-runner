-- the ship's hold: no more than keep=N magazines; the maker's hand stops there (wired to the hub), what is over goes down to the planet's pad
local keep = tonumber(ARGS.kv.keep or 1500) local s, h
for _, p in pairs(game.forces.player.platforms) do if p.name == "ship" then s = p.surface h = p.hub end end
local L = h.get_logistic_sections() local sec for _, x in pairs(L.sections) do if x.group == "mags" then sec = x end end sec = sec or L.add_section("mags")
sec.set_slot(1, {value = {type = "item", name = "firearm-magazine", quality = "normal", comparator = "="}, min = 0, max = keep})
local i = s.find_entities_filtered{type = "inserter", position = {4.5, 1.5}, radius = 0.4}[1]
local R = defines.wire_connector_id.circuit_red
i.get_wire_connector(R, true).connect_to(h.get_wire_connector(R, true), false)
local hc = h.get_or_create_control_behavior() pcall(function() hc.read_contents = true end)
local c = i.get_or_create_control_behavior() c.circuit_enable_disable = true
c.circuit_condition = {first_signal = {type = "item", name = "firearm-magazine"}, comparator = "<", constant = keep}
rcon.print("hand at " .. i.position.x .. "," .. i.position.y .. " capped; trash slots " .. tostring(h.get_inventory(defines.inventory.hub_trash) and #h.get_inventory(defines.inventory.hub_trash)))
