local s=game.surfaces.nauvis local o={}
for _,l in pairs(s.find_entities_filtered{name="locomotive"}) do local c=l.train.get_schedule() o[#o+1]=serpent.line(c.get_interrupts()) break end
for _,t in pairs(s.find_entities_filtered{name="train-stop"}) do if t.backer_name=="Fuel" then local l=s.find_entities_filtered{name="locomotive"}[1] local r=game.train_manager.request_train_path{train=l.train,goals={t}} o[#o+1]="fuel stop path "..tostring(r.found_path).." length "..tostring(r.total_length) end end
rcon.print(table.concat(o,"\n"))
