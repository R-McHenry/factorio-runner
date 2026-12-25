local s=game.surfaces[1]
for _,e in pairs(s.find_entities_filtered{type="assembling-machine",name="chemical-plant",force="player"}) do local n for k,v in pairs(defines.entity_status) do if v==e.status then n=k end end
local r=e.get_recipe() rcon.print(e.position.x..","..e.position.y.." "..(r and r.name or "-").." "..n.." "..serpent.line(e.get_fluid_contents()).." "..serpent.line(e.get_output_inventory().get_contents()).." p"..e.products_finished) end
for _,e in pairs(s.find_entities_filtered{type="unit-spawner",area={{-330,-120},{0,260}}}) do rcon.print("nest "..e.position.x..","..e.position.y) end
local x0,y0,x1,y1=9999,9999,-9999,-9999
for _,p in pairs(s.find_entities_filtered{type="resource",name="iron-ore",area={{-300,0},{-100,200}}}) do x0=math.min(x0,p.position.x) x1=math.max(x1,p.position.x) y0=math.min(y0,p.position.y) y1=math.max(y1,p.position.y) end
rcon.print("iron W "..x0..","..y0.." "..x1..","..y1.." total "..(function() local t=0 for _,p in pairs(s.find_entities_filtered{type="resource",name="iron-ore",area={{-300,0},{-100,200}}}) do t=t+p.amount end return t end)())
for _,e in pairs(s.find_entities_filtered{type="roboport",force="player",area={{-300,-200},{60,200}}}) do rcon.print("port "..e.position.x..","..e.position.y) end
local net=s.find_logistic_network_by_position({-8,0},"player") or s.find_entities_filtered{type="roboport",force="player"}[1].logistic_network
for _,n in pairs{"rail","train-stop","rail-signal","rail-chain-signal","locomotive","cargo-wagon","iron-stick","big-electric-pole","substation","steel-chest","fast-inserter","stack-inserter","bulk-inserter","electric-mining-drill","transport-belt","fast-transport-belt","roboport","stone-furnace","steel-furnace","electric-furnace","underground-belt","splitter","engine-unit","laser-turret","gun-turret"} do rcon.print(n.." "..net.get_item_count(n)) end
