-- What the hold has above normal quality.
local h for _,p in pairs(game.forces.player.platforms) do h=h or p.hub end for _,c in pairs(h.get_inventory(defines.inventory.hub_main).get_contents()) do if c.quality~="normal" then rcon.print(c.quality.." "..c.name.." "..c.count) end end
