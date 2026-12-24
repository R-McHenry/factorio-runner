local S=game.surfaces.nauvis local o={} local v=S.find_entities_filtered{type='spider-vehicle'}[1]
o[#o+1]='at '..serpent.line(v.position)..' health '..v.health o[#o+1]=serpent.line(v.get_inventory(defines.inventory.spider_trunk).get_contents())
o[#o+1]='slots '..#v.get_inventory(defines.inventory.spider_trunk)..' free '..v.get_inventory(defines.inventory.spider_trunk).count_empty_stacks()
local g=v.grid for _,e in pairs(g.equipment) do o[#o+1]=e.name..' e='..math.floor(e.energy) end
local c=v.logistic_cell if c then o[#o+1]='robots '..c.logistic_network.all_construction_robots..' avail '..c.logistic_network.available_construction_robots..' radius '..c.construction_radius end
for _,p in pairs(S.find_entities_filtered{type='item-request-proxy'}) do o[#o+1]='proxy '..serpent.line(p.position)..' '..(p.proxy_target and p.proxy_target.name or '?')..' '..serpent.line(p.item_requests) end
for _,p in pairs(S.find_entities_filtered{type='entity-ghost'}) do o[#o+1]='ghost '..p.ghost_name..serpent.line(p.position) end
rcon.print(table.concat(o,'\n'))
