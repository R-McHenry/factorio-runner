local s=game.surfaces.nauvis local o={} local f=game.forces.player local k=f.get_kill_count_statistics(s).output_counts for _,n in pairs{'construction-robot','logistic-robot','laser-turret','gun-turret','flamethrower-turret','stone-wall','roboport','stone-furnace','electric-mining-drill','locomotive'} do o[#o+1]=n..'='..tostring(k[n] or 0) end
local d=0 for _,e in pairs(s.find_entities_filtered{type='construction-robot'}) do d=d+1 o[#o+1]=math.floor(e.position.x)..','..math.floor(e.position.y)..'h'..math.floor(e.health)..'e'..math.floor(e.energy/1e4) end
rcon.print(table.concat(o,' '))
