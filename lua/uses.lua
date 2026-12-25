-- who eats an item: every machine whose recipe takes it, times made x need   uses.lua of=steel-plate
local it=ARGS.kv.of local o={} local st=game.forces.player.get_item_production_statistics(game.surfaces.nauvis)
for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type={"assembling-machine","furnace"},force="player"}) do local r=e.get_recipe() if r then for _,i in pairs(r.ingredients) do if i.name==it then o[r.name]=(o[r.name] or 0) end end end end
local t={} for n in pairs(o) do t[#t+1]=n.." made "..st.get_input_count(n) end
local f=defines.flow_precision_index rcon.print(it..": last 10 min made "..math.floor(st.get_flow_count{name=it,category="input",precision_index=f.ten_minutes}).."/min used "..math.floor(st.get_flow_count{name=it,category="output",precision_index=f.ten_minutes}).."/min | "..table.concat(t,"; "))
