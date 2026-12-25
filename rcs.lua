-- what holds back each bench of the blue chain: product, speed, status, what it holds
local s=game.surfaces.nauvis local inv={} for k,v in pairs(defines.entity_status) do inv[v]=k end
local o={string.format("%.1fm",game.tick/3600)} local agg={}
for _,m in pairs(s.find_entities_filtered{type="assembling-machine"}) do local r=m.get_recipe() if r then local n=r.name
 if n=="advanced-circuit" or n=="chemical-science-pack" or n=="plastic-bar" or n=="engine-unit" or n=="processing-unit" or n=="sulfur" or n:find("oil") or n:find("cracking") or n=="copper-cable" or n=="electronic-circuit" then
 local k=n.." "..(inv[m.status] or "?") agg[k]=agg[k] or {0,0} agg[k][1]=agg[k][1]+1 agg[k][2]=agg[k][2]+m.crafting_speed end end end
local ks={} for k in pairs(agg) do ks[#ks+1]=k end table.sort(ks) for _,k in ipairs(ks) do o[#o+1]=k.." x"..agg[k][1].." speed "..string.format("%.1f",agg[k][2]) end
local l={} for _,m in pairs(s.find_entities_filtered{type="lab"}) do local k=inv[m.status] l[k]=(l[k] or 0)+1 end for k,v in pairs(l) do o[#o+1]="lab "..k.." "..v end
rcon.print(table.concat(o,"\n"))
