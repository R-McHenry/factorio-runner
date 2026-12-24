-- copper: every drill on copper by status and place, the copper smelters by status, copper ore on belts in boxes of 40
local s=game.surfaces.nauvis local n={} for k,v in pairs(defines.entity_status) do n[v]=k end
local by={} for _,d in pairs(s.find_entities_filtered{type="mining-drill",force="player"}) do local t=d.mining_target if (t and t.name=="copper-ore") then local k=math.floor(d.position.x/60)*60 ..","..math.floor(d.position.y/60)*60 .." "..(n[d.status] or "?") by[k]=(by[k] or 0)+1 end end
for k,v in pairs(by) do rcon.print("drill "..k.." "..v) end
local f={} for _,d in pairs(s.find_entities_filtered{type="furnace",force="player"}) do local r=d.get_recipe() or d.previous_recipe and d.previous_recipe.name local nm=type(r)=="table" and r.name or type(r)=="string" and r or (r and r.name) or "none" if type(nm)=="table" then nm=nm.name end local k=nm.." "..math.floor(d.position.x/30)*30 ..","..math.floor(d.position.y/30)*30 .." "..(n[d.status] or "?") f[k]=(f[k] or 0)+1 end
for k,v in pairs(f) do rcon.print("furn "..k.." "..v) end
local b={} for _,e in pairs(s.find_entities_filtered{type={"transport-belt","underground-belt"},force="player"}) do local c=e.get_item_count and e.get_item_count("copper-ore") or 0 if c>0 then local k=math.floor(e.position.x/40)*40 ..","..math.floor(e.position.y/40)*40 b[k]=(b[k] or 0)+c end end
local o="" for k,v in pairs(b) do o=o.." ("..k..")="..v end rcon.print(o)
local r={} for _,e in pairs(s.find_entities_filtered{type={"construction-robot","logistic-robot"},force="player"}) do local k=e.name.." "..math.floor(e.position.x/50)*50 ..","..math.floor(e.position.y/50)*50 r[k]=(r[k] or 0)+1 end o="" for k,v in pairs(r) do o=o.." "..k.."="..v end rcon.print(o)
