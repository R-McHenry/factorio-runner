-- frf: Fulgora's third bench turned to rocket fuel, the cracker's gate with it, the sorter's battery hand to solid fuel
local s=game.surfaces.fulgora local m=s.find_entities_filtered{name="assembling-machine-2",position={-36.5,-99.5},radius=1}[1] local ch=s.find_entities_filtered{name="storage-chest",position={-36.5,-96.5},radius=1}[1]
for _,i in pairs(m.set_recipe("rocket-fuel") or {}) do ch.insert{name=i.name,count=i.count} end m.direction=12
local function gate(e,i,op,n) local b=e.get_control_behavior() local c=b and b.logistic_condition if c and c.first_signal then c.first_signal={type="item",name=i} c.comparator=op c.constant=n b.logistic_condition=c end end
for _,e in pairs(s.find_entities_filtered{type={"inserter","assembling-machine"},position={-36.5,-99.5},radius=2.8}) do gate(e,"rocket-fuel","<",300) end
local r=s.find_entities_filtered{name="requester-chest",position={-36.5,-102.5},radius=1}[1].get_logistic_sections().sections[1] r.clear_slot(1) r.set_slot(1,{value={type="item",name="solid-fuel",quality="normal",comparator="="},min=200})
for _,e in pairs(s.find_entities_filtered{type="assembling-machine"}) do local q=e.get_recipe() if q and q.name=="heavy-oil-cracking" then gate(e,"rocket-fuel","<",300) end end
for _,e in pairs(s.find_entities_filtered{type="inserter",area={{-62,-112},{-28,-90}}}) do local f=e.get_filter(1) if f and f.name=="battery" then e.set_filter(1,"solid-fuel") gate(e,"solid-fuel","<",1500) end end
rcon.print("dir "..m.direction.." "..m.get_recipe().name)
