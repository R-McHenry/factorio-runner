-- A player's hand on the turret's window: every gun turret under MIN rounds asks the robots for rounds up to TO.   refill.lua min=5 to=10 [round=firearm-magazine]
local kv,F,s=ARGS.kv,game.forces.player,game.surfaces.nauvis local lo,to=tonumber(kv.min or 5),tonumber(kv.to or 10) local n=0 local item=kv.round or "firearm-magazine"
local have=0 for _,w in pairs(F.logistic_networks.nauvis or {}) do have=have+w.get_item_count(item) end if kv.rich and have>tonumber(kv.rich) then lo,to=lo+5,to+10 end      -- a full store: fuller turrets
for _,e in pairs(s.find_entities_filtered{name="gun-turret",force=F}) do local i=e.get_inventory(1) local c=i.get_item_count()
  local item=c>0 and i[1].name or item
  if c<lo and have>0 and not e.item_request_proxy and not e.to_be_deconstructed() then have=have-(to-c)
    s.create_entity{name="item-request-proxy",position=e.position,force=F,target=e,modules={{id={name=item},items={in_inventory={{inventory=1,stack=0,count=to-c}}}}}} n=n+1 end end
rcon.print(n.." turrets ask for rounds; "..have.." left")
