-- step 1 of a player's change in flight: take up the upper metal collector, its hand and its belt piece (what they hold goes to the hub)
local p for _,q in pairs(game.forces.player.platforms) do p=q end local s=p.surface local h=p.hub.position local n=0
for _,w in pairs{{"asteroid-collector",-22.5,1.5},{"stack-inserter",-20.5,1.5},{"turbo-transport-belt",-19.5,1.5},{"turbo-transport-belt",-19.5,2.5}} do for _,e in pairs(s.find_entities_filtered{name=w[1],position={h.x+w[2],h.y+w[3]},radius=.6}) do if e.order_deconstruction(p.force) then n=n+1 end end end rcon.print("to take up: "..n)
