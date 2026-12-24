local S=game.surfaces.nauvis local o={} local e=S.find_entities_filtered{name='nuclear-reactor'}[1]
for k,v in pairs(defines.entity_status) do if v==e.status then o[#o+1]='reactor '..k end if v==29 then o[#o+1]='29 '..k end if v==60 then o[#o+1]='60 '..k end end
for _,i in pairs(e.get_fuel_inventory().get_contents()) do o[#o+1]='fuel '..i.name..' '..i.count end
for _,i in pairs(e.burner.burnt_result_inventory.get_contents()) do o[#o+1]='burnt '..i.name..' '..i.count end
for _,h in pairs(S.find_entities_filtered{name={'heat-exchanger','steam-turbine','heat-pipe'},force='player'}) do local f=h.fluids_count and h.fluids_count>0 and h.get_fluid(1) o[#o+1]=h.name..' '..h.position.x..','..h.position.y..' '..(h.temperature and math.floor(h.temperature) or '')..' '..(f and (f.name..math.floor(f.amount)) or '') end
for _,h in pairs(S.find_entities_filtered{area={{-25,-22},{0,-4}},force='player'}) do if h.name~='heat-pipe' then local st='?' for k,v in pairs(defines.entity_status) do if v==h.status then st=k end end o[#o+1]=h.name..' '..h.position.x..','..h.position.y..' '..st end end
for _,h in pairs(S.find_entities_filtered{name='offshore-pump'}) do o[#o+1]='pump '..h.position.x..','..h.position.y..' '..h.status end
rcon.print(table.concat(o,'\n'))
