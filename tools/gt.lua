local s=game.surfaces.gleba for _,e in pairs(s.find_entities_filtered{name="gun-turret",force="player"}) do local i=e.get_inventory(defines.inventory.turret_ammo) rcon.print("T "..e.position.x..","..e.position.y.." am "..i.get_item_count().." hp "..math.floor(e.health).." k "..e.kills.." proxy "..tostring(e.item_request_proxy~=nil)) end
local F=game.forces.player local st=F.get_kill_count_statistics(s) rcon.print("killed "..serpent.line(st.input_counts)) rcon.print("lost "..serpent.line(st.output_counts))
for _,e in pairs(s.find_entities_filtered{type="unit-spawner",position={-45,-310},radius=220}) do rcon.print(e.name.." "..e.position.x..","..e.position.y) end
rcon.print("evo "..game.forces.enemy.get_evolution_factor(s))
for _,n in pairs(F.logistic_networks.gleba or {}) do rcon.print(#n.cells.." mags "..n.get_item_count("firearm-magazine").." con "..n.available_construction_robots.."/"..n.all_construction_robots) end
local p=s.find_entities_filtered{name="cargo-landing-pad"}[1] if p then rcon.print("pad "..serpent.line(p.get_inventory(1).get_contents()):gsub('quality = "normal"',''):sub(1,1200)) end
