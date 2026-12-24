local s=game.surfaces.fulgora
for _,e in pairs(s.find_entities_filtered{name={'requester-chest','storage-chest','passive-provider-chest','active-provider-chest','iron-chest','steel-chest'}}) do
 local r='' if e.name=='requester-chest' then local p=e.get_requester_point() for _,sec in pairs(p.sections) do for _,f in pairs(sec.filters) do if f.value then r=r..' '..f.value.name..'='..f.min end end end end
 local c={} for _,i in pairs(e.get_inventory(1).get_contents()) do c[#c+1]=i.name..':'..i.count end
 rcon.print(e.name..' '..math.floor(e.position.x)..','..math.floor(e.position.y)..' ['..r..' ] '..table.concat(c,' '):sub(1,200)) end
local n=game.forces.player.find_logistic_network_by_position({-44,-87},s) rcon.print('req avail '..n.get_item_count('requester-chest'))
