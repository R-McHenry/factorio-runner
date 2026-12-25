-- a disposal recycler on Fulgora turned to another surplus: x= y= (its asking chest) item= keep=
local s=game.surfaces.fulgora local X,Y=tonumber(ARGS.kv.x)+.5,tonumber(ARGS.kv.y)+.5 local c=s.find_entities_filtered{name='requester-chest',position={X,Y}}[1]
local x=c.get_logistic_point(defines.logistic_member_index.logistic_container).sections[1] for i=x.filters_count,1,-1 do x.clear_slot(i) end x.set_slot(1,{value={type='item',name=ARGS.kv.item,quality='normal',comparator='='},min=tonumber(ARGS.kv.n or 400)})
local h=s.find_entities_filtered{type='inserter',position={X,Y-1}}[1] h.get_or_create_control_behavior().logistic_condition={first_signal={type='item',name=ARGS.kv.item},comparator='>',constant=tonumber(ARGS.kv.keep)} rcon.print(h.name..' '..ARGS.kv.item..' above '..ARGS.kv.keep)
