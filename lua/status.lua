-- Reading only: every machine's status, grouped; the hub's stock; power; ghosts. ARGS [surface=platform-N] [all=1]
local ARGS=ARGS or {kv={},words={}} local F=game.forces.player
for _,p in pairs(F.platforms) do if p.surface and p.hub and (not ARGS.kv.surface or p.surface.name==ARGS.kv.surface) then local s=p.surface
 local names={} for k,v in pairs(defines.entity_status) do names[v]=k end
 local t={} for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","furnace","lab","asteroid-collector","thruster","ammo-turret"}}) do
  local r="" if e.type=="assembling-machine" or e.type=="furnace" then local q=e.get_recipe() r=q and q.name or "-" end
  local k=e.name.." "..r.." "..(names[e.status] or "?") t[k]=(t[k] or 0)+1 end
 local o={} for k,n in pairs(t) do o[#o+1]=n.."x "..k end table.sort(o,function(a,b) return a:match(" .*")<b:match(" .*") end) rcon.print(table.concat(o,"\n"))
 local inv=p.hub.get_inventory(defines.inventory.hub_main) local c={} for _,i in pairs(inv.get_contents()) do c[#c+1]=i.name.."="..i.count end table.sort(c) rcon.print("HUB free "..inv.count_empty_stacks().."/"..#inv.."  "..table.concat(c," "))
 local g={} for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost"}}) do g[e.ghost_name]=(g[e.ghost_name] or 0)+1 end rcon.print("ghosts "..serpent.line(g))
 local pole=s.find_entities_filtered{type="electric-pole",limit=1}[1] if pole then local st=pole.electric_network_statistics local u,m=0,0 for n in pairs(st.input_counts) do u=u+st.get_flow_count{name=n,category="input",precision_index=defines.flow_precision_index.one_minute} end for n in pairs(st.output_counts) do m=m+st.get_flow_count{name=n,category="output",precision_index=defines.flow_precision_index.one_minute} end rcon.print(string.format("power use %.2f MW made %.2f MW",u*60/1e6,m*60/1e6)) end
 end end
local r=F.current_research rcon.print("tick "..game.tick.." h "..string.format("%.2f",game.tick/216000).." research "..(r and r.name.." "..math.floor(F.research_progress*100).."%" or "none"))
