local s=game.surfaces.nauvis local o={} local N={} for k,v in pairs(defines.entity_status) do N[v]=k end
for _,e in pairs(s.find_entities_filtered{type={'logistic-container','container'},force='player'}) do local n=e.get_item_count('construction-robot') if n>0 then o[#o+1]=e.name..e.position.x..','..e.position.y..'='..n end end
for _,e in pairs(s.find_entities_filtered{force='player',area={{4,7},{12,14}}}) do o[#o+1]=e.name..e.position.x..','..e.position.y..' '..(e.type=='inserter' and N[e.status]..' d'..e.direction or '') end
for _,p in pairs(s.find_entities_filtered{type='roboport',force='player'}) do local i=p.get_inventory(defines.inventory.roboport_robot) o[#o+1]=p.position.x..','..p.position.y..' '..serpent.line(i.get_contents()):gsub(', quality = "normal"','') end
rcon.print(table.concat(o,'\n'))
