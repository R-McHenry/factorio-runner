-- where the enemy is: units inside the home box counted by 32-cell squares, and what of ours is damaged
local s,F=game.surfaces.nauvis,game.forces.player local g,o={},{} 
for _,e in pairs(s.find_entities_filtered{type="unit",force="enemy",area={{-130,-90},{130,102}}}) do local k=math.floor(e.position.x/16)*16 ..","..math.floor(e.position.y/16)*16 g[k]=(g[k] or 0)+1 end
for k,v in pairs(g) do if v>=3 then o[#o+1]=k.."x"..v end end
local t={} for _,e in pairs(s.find_entities_filtered{name="gun-turret",force=F}) do local k=math.floor(e.position.x/16)*16 ..","..math.floor(e.position.y/16)*16 local c=e.get_inventory(1).get_item_count() t[k]=t[k] or {0,0} t[k][1]=t[k][1]+1 t[k][2]=t[k][2]+c end
local r={} for k,v in pairs(t) do r[#r+1]=k..":"..v[1].."/"..v[2] end
local b=F.get_entity_build_count_statistics(s) local k=F.get_kill_count_statistics(s) local n=0 for _,v in pairs(k.output_counts) do n=n+v end
local kk=0 for _,v in pairs(k.input_counts) do kk=kk+v end
rcon.print("W "..("%.1f"):format(game.tick/3600).." foe "..table.concat(o," ").." | guns "..table.concat(r," ").." | lost "..n.." kills "..kk)
