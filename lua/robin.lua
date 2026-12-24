-- A player's hand: construction robots lying in store go into the roboport with the fewest.   robin.lua n=10
local s,F=game.surfaces.nauvis,game.forces.player local net for _,w in pairs(F.logistic_networks.nauvis or {}) do if not net or #w.cells>#net.cells then net=w end end
local have=net.get_item_count("construction-robot") have=0 for _,c in pairs(s.find_entities_filtered{type="logistic-container",force=F}) do have=have+c.get_inventory(1).get_item_count("construction-robot") end
local n=math.min(have,tonumber(ARGS.kv.n or 10)) if n>0 then local p for _,e in pairs(net.cells) do local o=e.owner local k=o.get_inventory(defines.inventory.roboport_robot).get_item_count("construction-robot") if not p or k<p[1] then p={k,o} end end
 local put=p[2].insert{name="construction-robot",count=n} local left=put for _,c in pairs(s.find_entities_filtered{type="logistic-container",force=F}) do if left<=0 then break end left=left-c.remove_item{name="construction-robot",count=left} end n=put end
rcon.print("R "..n.." robots into a port; all "..net.all_construction_robots)
