-- spent.lua: drills with nothing left under them are ordered out, back into stock
local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type="mining-drill",force="player"}) do if e.status==defines.entity_status.no_minable_resources then e.order_deconstruction("player") n=n+1 end end rcon.print("spent drills "..n)
