local s=game.surfaces.nauvis local o={} local n=game.forces.player.find_logistic_network_by_position({97,12},s)
for _,i in pairs{'construction-robot','logistic-robot','pipe','pipe-to-ground','medium-electric-pole','transport-belt','electric-mining-drill','flamethrower-turret','laser-turret','gun-turret','piercing-rounds-magazine','firearm-magazine','electronic-circuit','advanced-circuit','iron-plate','copper-plate','steel-plate','battery','coal','repair-pack','stone-wall','rocket','stone','stone-brick','space-science-pack','roboport'} do o[#o+1]=i..'='..n.get_item_count(i) end
o[#o+1]='cons '..n.available_construction_robots..'/'..n.all_construction_robots..' log '..n.available_logistic_robots..'/'..n.all_logistic_robots
local ore={} for _,e in pairs(s.find_entities_filtered{name='iron-ore'}) do local k=math.floor(e.position.x/64)*64 ..','..math.floor(e.position.y/64)*64 ore[k]=(ore[k] or 0)+e.amount end
for k,v in pairs(ore) do o[#o+1]='\nFe '..k..' '..math.floor(v/1000)..'k' end
rcon.print(table.concat(o,' '))
