-- hands X0 Y0 X1 Y1: every inserter in the box: place, status, gates, filters, what it takes from and gives to, what it holds
local w=ARGS.words local x0,y0,x1,y1=tonumber(w[1]),tonumber(w[2]),tonumber(w[3]),tonumber(w[4]) local s=game.surfaces.nauvis local n={} for k,v in pairs(defines.entity_status) do n[v]=k end
for _,e in pairs(s.find_entities_filtered{type="inserter",force="player",area={{x0,y0},{x1,y1}}}) do local b=e.get_control_behavior()
 local function c(x) return x and x.first_signal and (x.first_signal.name..x.comparator..tostring(x.second_signal and x.second_signal.name or x.constant)) or "" end
 local a="" if b then if b.circuit_enable_disable then a=c(b.circuit_condition) end if b.connect_to_logistic_network then a=a.."|"..c(b.logistic_condition) end if b.circuit_set_filters then a=a.." setsfilter" end end
 local f="" for i=1,e.filter_slot_count do local x=e.get_filter(i) if x then f=f..x.name.." " end end
 rcon.print(e.position.x..","..e.position.y.." "..(n[e.status] or "?").." ["..a.."] f:"..f..(e.pickup_target and e.pickup_target.name or "-").." > "..(e.drop_target and e.drop_target.name or "-")..(e.held_stack.valid_for_read and " HOLDS "..e.held_stack.name.." "..e.held_stack.count or "")) end
