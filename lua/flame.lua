-- each flame turret: where, its fuel, its kills
local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name="flamethrower-turret"}) do local f="dry" for k,v in pairs(e.get_fluid_contents()) do f=k.."="..math.floor(v) end o[#o+1]=math.floor(e.position.x)..","..math.floor(e.position.y).." "..f.." kills "..e.kills end rcon.print(#o.." flame turrets: "..table.concat(o,"; "))
