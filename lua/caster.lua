-- one caster, two goods: x= y= on= a= b= ra= rb= low=N. It casts whichever is short; both plenty, it stays. As a player turns a recipe
local kv=ARGS.kv local s=game.surfaces[kv.on] local m=s.find_entities_filtered{name="foundry",position={tonumber(kv.x),tonumber(kv.y)},radius=1}[1] local net=s.find_logistic_network_by_position(m.position,"player")
local na,nb=net.get_item_count(kv.a),net.get_item_count(kv.b) local want=na<nb and kv.ra or kv.rb local low=tonumber(kv.low)
if math.min(na,nb)<low and m.get_recipe() and m.get_recipe().name~=want then for _,i in pairs(m.set_recipe(want) or {}) do local n=i.count while n>0 do local k=net.insert({name=i.name,count=n}) if k==0 then break end n=n-k end end rcon.print("turned to "..want.." ("..na.." "..nb..")") end
