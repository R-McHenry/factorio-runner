-- the switch in every silo's window: automatic requests from space platforms. No ARGS
for _, sf in pairs(game.surfaces) do for _, e in pairs(sf.find_entities_filtered{name = "rocket-silo", force = "player"}) do e.use_transitional_requests = true rcon.print(sf.name .. " silo " .. e.position.x .. "," .. e.position.y .. " auto " .. tostring(e.use_transitional_requests)) end end
