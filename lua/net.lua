local s=game.surfaces.nauvis
for _,n in pairs(game.forces.player.logistic_networks.nauvis or {}) do rcon.print("net: bots "..n.available_logistic_robots.."/"..n.all_logistic_robots.." build "..n.available_construction_robots.."/"..n.all_construction_robots.." ports "..#n.cells) end
for _,c in pairs(s.find_entities_filtered{name={"requester-chest"}}) do local i={} for _,x in pairs(c.get_inventory(1).get_contents()) do i[#i+1]=x.name.."="..x.count end rcon.print("req "..c.position.x..","..c.position.y.." "..table.concat(i," ")) end
local t={} for _,c in pairs(s.find_entities_filtered{type="logistic-container"}) do for _,x in pairs(c.get_inventory(1).get_contents()) do if x.name=="coal" then rcon.print("coal "..x.count.." in "..c.name.." "..c.position.x..","..c.position.y) end end end
