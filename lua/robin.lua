-- A player's hand: robots lying in store go into the roboports, each kind to the port that holds the fewest.   robin.lua [n=10]
local s,F=game.surfaces.nauvis,game.forces.player local net for _,w in pairs(F.logistic_networks.nauvis or {}) do if not net or #w.cells>#net.cells then net=w end end
local o={} for _,it in pairs{"construction-robot","logistic-robot"} do local have=0 local cs=s.find_entities_filtered{type="logistic-container",force=F} for _,c in pairs(cs) do have=have+c.get_inventory(1).get_item_count(it) end
 local n=math.min(have,tonumber((ARGS and ARGS.kv.n) or 10)) if n>0 then local p for _,e in pairs(net.cells) do local w=e.owner local k=w.get_inventory(defines.inventory.roboport_robot).get_item_count() if not p or k<p[1] then p={k,w} end end
  local put=p[2].insert{name=it,count=n} n=put for _,c in pairs(cs) do if put<=0 then break end put=put-c.remove_item{name=it,count=put} end end o[#o+1]=it.." +"..n end
rcon.print("R "..table.concat(o," ").." all "..net.all_construction_robots.." "..net.all_logistic_robots)
