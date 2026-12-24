-- the state of the two grids: charge, switch, and what the engines gave
local s=game.surfaces.nauvis local sw=s.find_entities_filtered{name="power-switch"}[1] local e,f,n=0,0,0 for _,b in pairs(s.find_entities_filtered{name="boiler",area={{105,-20},{140,-5}}}) do if b.position.x>120 then e=e+b.get_inventory(1).get_item_count() else f=f+b.get_inventory(1).get_item_count() end end
local ac=0 for _,a in pairs(s.find_entities_filtered{type="accumulator",area={{128,-30},{145,0}}}) do ac=ac+a.energy/2e5 end
local st=s.find_entities_filtered{type="electric-pole",position={98.5,-32.5},radius=.6}[1].electric_network_statistics local r={} for k,v in pairs(st.output_counts) do r[#r+1]=k..string.format("=%.1fMW",st.get_flow_count{name=k,category="output",precision_index=defines.flow_precision_index.one_minute}*60/1e6) end
local ro=0 local lo=0 for _,p in pairs(s.find_entities_filtered{type="roboport"}) do ro=ro+p.energy/1e8 lo=lo+1 end
rcon.print(string.format("t%d switch %s charge %.0f fuel west %d east %d ports %.1f of %d  ",game.tick,tostring(sw.power_switch_state),ac,f,e,ro,lo)..table.concat(r," "))
