-- fsil: Fulgora's silo: status, parts, what it holds, the chests, solid fuel riding, fuel bench
local s=game.surfaces.fulgora local n={} for k,v in pairs(defines.entity_status) do n[v]=k end local z=s.find_entities_filtered{name="rocket-silo"}[1] if not z then rcon.print("no silo") return end
local o="" for i=1,z.get_max_inventory_index() do local v=z.get_inventory(i) if v then for _,c in pairs(v.get_contents()) do o=o.." "..i..":"..c.name.."="..c.count end end end
rcon.print("silo "..n[z.status].." parts "..z.rocket_parts.." rocket "..z.rocket_silo_status..o)
for _,c in pairs(s.find_entities_filtered{name="requester-chest",area={{-40,-89},{-37,-80}}}) do o="" for _,k in pairs(c.get_inventory(1).get_contents()) do o=o.." "..k.name.."="..k.count end rcon.print("chest"..o) end
local m=s.find_entities_filtered{name="assembling-machine-2",position={-36.5,-99.5},radius=1}[1] rcon.print("fuel bench "..n[m.status].." made "..m.products_finished.." solid "..m.get_item_count("solid-fuel").." light "..serpent.line(m.get_fluid_contents()))
local net=s.find_logistic_network_by_position({-38,-84},"player") o="" for _,i in pairs{"rocket-fuel","solid-fuel","processing-unit","low-density-structure","electromagnetic-science-pack","steel-plate","electronic-circuit","holmium-plate"} do o=o.." "..i.."="..net.get_item_count(i) end rcon.print(o)
