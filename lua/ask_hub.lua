-- the platform's standing order from the ground.   ask_hub.lua name=Firstlight item=iron-plate n=100     (and the silo serves platforms by itself)
local kv,F=ARGS.kv,game.forces.player local p for _,q in pairs(F.platforms) do if q.name==kv.name then p=q end end if not p or not p.hub then rcon.print("A no hub yet") return end
if #p.surface.find_entities_filtered{name="asteroid-collector"}+#p.surface.find_entities_filtered{ghost_name="asteroid-collector"}==0 then rcon.print("A not before the station is laid") return end
for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name="rocket-silo"}) do e.use_transitional_requests=true end
local pt=p.hub.get_logistic_point(defines.logistic_member_index.space_platform_hub_requester) local sec=pt.get_section(1) or pt.add_section() if sec.type~=defines.logistic_section_type.manual_controlled then sec=pt.sections[2] or pt.add_section() end
sec.set_slot(tonumber(kv.slot or 1),{value={type="item",name=kv.item,quality="normal",comparator="="},min=tonumber(kv.n),import_from="nauvis",minimum_delivery_count=tonumber(kv.load or 1)}) rcon.print("A asks "..kv.item.." "..kv.n.." sections "..#pt.sections)
