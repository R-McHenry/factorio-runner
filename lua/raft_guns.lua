-- the raft's guns, their rounds and health; asteroids near; belt rounds; what was lost
for _,p in pairs(game.forces.player.platforms) do local s=p.surface local o={}
 for _,g in pairs(s.find_entities_filtered{type="ammo-turret"}) do o[#o+1]=math.floor(g.position.x)..","..math.floor(g.position.y).." r"..g.get_item_count("firearm-magazine").." h"..math.floor(g.health) end
 rcon.print(table.concat(o,"  ")) local b=0 for _,e in pairs(s.find_entities_filtered{type={"transport-belt","underground-belt"}}) do for i=1,e.get_max_transport_line_index() do b=b+e.get_transport_line(i).get_item_count("firearm-magazine") end end
 local a={} for _,e in pairs(s.find_entities_filtered{type="asteroid"}) do a[e.name]=(a[e.name] or 0)+1 end
 local gh={} for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost"}}) do gh[e.ghost_name]=(gh[e.ghost_name] or 0)+1 end
 rcon.print("belt "..b.." asteroids "..serpent.line(a).." ghosts "..serpent.line(gh).." plates "..p.hub.get_item_count("iron-plate").." rounds "..p.hub.get_item_count("firearm-magazine"))
 local k=game.forces.player.get_entity_build_count_statistics(s) end
