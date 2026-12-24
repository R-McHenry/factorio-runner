-- the home economy at a glance: power, every machine kind by recipe and state, belts of plates
local s=game.surfaces[(ARGS and ARGS.kv.surface) or "nauvis"] local f=game.forces.player
local st={} for k,v in pairs(defines.entity_status) do st[v]=k end
local c={} 
for _,e in pairs(s.find_entities_filtered{force=f,type={"assembling-machine","furnace","mining-drill","boiler","generator","reactor","lab","rocket-silo"}}) do
 local r="" if e.type=="assembling-machine" or e.type=="rocket-silo" then local q=e.get_recipe() r=q and q.name or "-" elseif e.type=="furnace" then local q=e.previous_recipe r=q and (type(q.name)=="string" and q.name or q.name.name) or "-" elseif e.type=="mining-drill" then r=e.mining_target and e.mining_target.name or "none" end
 local k=e.name.."/"..r c[k]=c[k] or {} local x=st[e.status] or "?" c[k][x]=(c[k][x] or 0)+1 end
local o={} for k,v in pairs(c) do local t={} for a,b in pairs(v) do t[#t+1]=a.."="..b end table.sort(t) o[#o+1]=k..": "..table.concat(t," ") end table.sort(o)
local p=s.find_entities_filtered{type="electric-pole",force=f}
local seen={} for _,q in pairs(p) do local id=q.electric_network_id if id and not seen[id] then seen[id]=true local x=q.electric_network_statistics local a=0 local w={} for n in pairs(x.output_counts) do local v=x.get_flow_count{name=n,category="output",precision_index=defines.flow_precision_index.one_minute} a=a+v if v>1e4 then w[#w+1]=n..string.format(" %.1f",v*60/1e6) end end o[#o+1]="NETWORK "..id.." "..string.format("%.1f MW ",a*60/1e6)..table.concat(w,", ").." at "..math.floor(q.position.x)..","..math.floor(q.position.y) end end
rcon.print(table.concat(o,"\n"))
