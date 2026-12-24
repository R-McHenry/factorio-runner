local s=game.surfaces.fulgora local c={} local n=0
for _,e in pairs(s.find_entities_filtered{type='transport-belt',area={{-70,-97},{-27,-78}}}) do for i=1,2 do for _,k in pairs(e.get_transport_line(i).get_contents()) do local q=(e.position.x<-69 and 'SCRAPLINE ' or '')..k.name c[q]=(c[q] or 0)+k.count end end end
rcon.print(serpent.line(c))
for _,e in pairs(s.find_entities_filtered{name='arithmetic-combinator'}) do local v=e.get_control_behavior() rcon.print(serpent.line(v.signals_last_tick)) end
for _,e in pairs(s.find_entities_filtered{name='fast-inserter',area={{-70,-97},{-68,-85}}}) do local st for k,v in pairs(defines.entity_status) do if v==e.status then st=k end end rcon.print(e.position.y..' '..st) end
