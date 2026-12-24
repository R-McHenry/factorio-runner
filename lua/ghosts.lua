-- reading only: what still waits to be built, by name, with one place each; and what the net holds of it
local s = game.surfaces.vulcanus local g, at = {}, {}
for _, e in pairs(s.find_entities_filtered{type = {'entity-ghost', 'item-request-proxy'}}) do local n = e.type == 'entity-ghost' and e.ghost_name or 'proxy' g[n] = (g[n] or 0) + 1 at[n] = math.floor(e.position.x) .. ',' .. math.floor(e.position.y) end
for n, c in pairs(g) do local have, d = 0, {} for _, net in pairs(game.forces.player.logistic_networks.vulcanus or {}) do local k = prototypes.item[n] and net.get_item_count(n) or 0 if k > 0 then d[#d+1] = k end end
rcon.print(string.format('%-26s %4d ghosts, in nets %s, e.g. %s', n, c, table.concat(d, '+'), at[n])) end
local m = #s.find_entities_filtered{to_be_deconstructed = true} rcon.print('to be taken: ' .. m) local r = {} for i, net in pairs(game.forces.player.logistic_networks.vulcanus or {}) do r[#r+1] = net.available_construction_robots .. '/' .. net.all_construction_robots end rcon.print('building robots free/all by net: ' .. table.concat(r, ' '))
