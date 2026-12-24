-- the silos: parts done, what lies inside, what the rockets hold; and what the store has of rocket freight.
for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type="rocket-silo"}) do
 local st="" for k,v in pairs(defines.entity_status) do if v==e.status then st=k end end
 local t={} for i=1,12 do local v=e.get_inventory(i) if v then for _,c in pairs(v.get_contents()) do t[#t+1]=i..":"..c.name.."="..c.count end end end
 rcon.print("silo @"..e.position.x..","..e.position.y.." "..st.." parts "..e.rocket_parts.." rocket_status "..tostring(e.rocket_silo_status).." "..table.concat(t," ")) end
local f=game.forces.player rcon.print("rockets launched "..f.rockets_launched)
for _,n in pairs(f.logistic_networks.nauvis or {}) do rcon.print(n.network_id.." foundation "..n.get_item_count("space-platform-foundation").." robots c "..n.all_construction_robots.." l "..n.all_logistic_robots.."/"..n.available_logistic_robots) end
