-- everything lying in chests of a surface, network totals and robots: on=
local s=game.surfaces[ARGS.kv.on]; local n={}
for _,e in pairs(s.find_entities_filtered{type={"logistic-container","container"},force="player"}) do for _,i in pairs(e.get_inventory(defines.inventory.chest).get_contents()) do n[i.name]=(n[i.name] or 0)+i.count end end
local t={} for k,v in pairs(n) do t[#t+1]=k.."="..v end table.sort(t) rcon.print(table.concat(t," "))
for _,net in pairs(game.forces.player.logistic_networks[s.name] or {}) do rcon.print("robots idle "..net.available_logistic_robots.."/"..net.all_logistic_robots.." build "..net.available_construction_robots.."/"..net.all_construction_robots) end
