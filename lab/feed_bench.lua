local s=game.surfaces.lab
-- free goods: every chest beside a Load stop gets that stop's item (its combinator says which)
for _,st in pairs(s.find_entities_filtered{type="train-stop",name="train-stop"}) do if st.backer_name=="Load" then
 local a=s.find_entities_filtered{name="arithmetic-combinator",position=st.position,radius=6}[1]
 local item for _,x in pairs(s.find_entities_filtered{name="arithmetic-combinator",position=st.position,radius=6}) do local p=x.get_control_behavior().parameters if p.first_signal and p.first_signal.type~="virtual" then item=p.first_signal.name end end
 for _,c in pairs(s.find_entities_filtered{name="steel-chest",position=st.position,radius=26}) do if math.abs(c.position.y-st.position.y)<2 then c.insert{name=item,count=2400} end end
 rcon.print("fed "..tostring(item)) end end
