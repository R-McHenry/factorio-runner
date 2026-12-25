local s=game.surfaces.nauvis local o={} local c={} for _,e in pairs(s.find_entities_filtered{type='transport-belt',area={{-60,20},{8,58}}}) do local k=e.position.y..'d'..e.direction c[k]=c[k] or {x=999,X=-999} c[k].x=math.min(c[k].x,e.position.x) c[k].X=math.max(c[k].X,e.position.x) for q=1,2 do for _,i in pairs(e.get_transport_line(q).get_contents()) do local z=i.name..q c[k][z]=(c[k][z] or 0)+i.count end end end
for k,v in pairs(c) do if v.X-v.x>4 then o[#o+1]=k..serpent.line(v) end end
for _,e in pairs(s.find_entities_filtered{type='furnace',area={{-60,20},{8,58}}}) do local r=e.get_recipe() or e.previous_recipe o[#o+1]=math.floor(e.position.x)..','..math.floor(e.position.y)..(r and ':'..(type(r.name)=='string' and r.name or r.name.name):sub(1,5) or '') end
for _,e in pairs(s.find_entities_filtered{type='logistic-container',area={{-60,20},{40,70}}}) do o[#o+1]=e.name..e.position.x..','..e.position.y..'='..e.get_item_count() end
rcon.print(table.concat(o,'\n'))
