-- launches so far, with the clock
local f=game.forces.player local p=nil for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name="rocket-silo"}) do p=e.rocket_parts.." st "..e.rocket_silo_status end
rcon.print(string.format("%d:%02d:%02d launches %d parts %s",math.floor(game.tick/216000),math.floor(game.tick/3600)%60,math.floor(game.tick/60)%60,f.rockets_launched,tostring(p)))
