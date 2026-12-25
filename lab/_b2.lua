local s=game.surfaces.nauvis local o={} for _,e in pairs(s.find_entities_filtered{force='player',area={{64,74},{142,77.9}}}) do if not e.type:find('robot') then local n=e.type=='entity-ghost' and 'G:'..e.ghost_name or e.name o[#o+1]=n:sub(1,12)..' '..e.position.x..','..e.position.y..'d'..e.direction end end
for _,e in pairs(s.find_entities_filtered{name={'steel-chest','passive-provider-chest','long-handed-inserter'},area={{105,34},{122,37}}}) do o[#o+1]=e.name..e.position.x..'='..e.get_item_count('coal') end
rcon.print(table.concat(o,' ; '))
