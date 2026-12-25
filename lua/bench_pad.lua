-- TEST BENCH ONLY (never in the run): a silo with a rocket and one pack in a chest, given by script
local s,F=game.surfaces.nauvis,game.forces.player F.technologies["rocket-silo"].researched=true
local w=ARGS.kv.what
if w=="silo" then for _,e in pairs(s.find_entities_filtered{area={{50,-48},{59,-38}},type={"entity-ghost"}}) do e.destroy() end local e=s.create_entity{name="rocket-silo",position={54.5,-42.5},force=F} e.set_recipe("rocket-part") e.rocket_parts=e.prototype.rocket_parts_required rcon.print("bench silo "..tostring(e.rocket_parts).." of "..e.prototype.rocket_parts_required) end
if w=="pack" then local c=s.find_entities_filtered{name="passive-provider-chest",position={56.5,-36.5}}[1] rcon.print("in "..c.insert{name="space-platform-starter-pack",count=1}) end
local e=s.find_entities_filtered{name="rocket-silo"}[1] if e then local N={} for k,v in pairs(defines.rocket_silo_status) do N[v]=k end local o={} for k,v in pairs(defines.inventory) do if k:find("silo") then local i=e.get_inventory(v) o[#o+1]=k.."="..(i and serpent.line(i.get_contents()) or "nil") end end rcon.print("silo "..N[e.rocket_silo_status].." parts "..e.rocket_parts.." "..table.concat(o," ")) end
