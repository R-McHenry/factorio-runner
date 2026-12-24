-- reading: made and used a minute over the last WINDOW (1m default 'one'), machines by state
local f=game.forces.player local st=f.get_item_production_statistics("nauvis") local fl=f.get_fluid_production_statistics("nauvis")
local P=defines.flow_precision_index[ARGS and ARGS.words[1] or "one_minute"] local o={}
for _,q in pairs({st,fl}) do local n={} for k in pairs(q.input_counts) do n[#n+1]=k end table.sort(n)
for _,k in ipairs(n) do o[#o+1]=string.format("%s %d (+%.0f -%.0f)",k,q.input_counts[k],q.get_flow_count{name=k,category="input",precision_index=P,count=false},q.get_flow_count{name=k,category="output",precision_index=P,count=false}) end end
rcon.print("tick "..game.tick.." "..table.concat(o,"; "))
local sn={} for k,v in pairs(defines.entity_status) do sn[v]=k end local c={}
for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force="player",type={"assembling-machine","furnace","mining-drill","lab","generator","rocket-silo"}}) do local r=e.name if e.type=="assembling-machine" then local g=e.get_recipe() r=r..":"..(g and g.name or "-") end c[r]=c[r] or {} local s=sn[e.status] or "?" c[r][s]=(c[r][s] or 0)+1 end
local q={} for k,v in pairs(c) do local t={} for a,b in pairs(v) do t[#t+1]=a.."="..b end q[#q+1]=k.." "..table.concat(t,",") end table.sort(q) rcon.print(table.concat(q,"\n"))
