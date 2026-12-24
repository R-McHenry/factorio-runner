-- Better rounds: the robots swap plain magazines for piercing ones, the turrets nearest X,Y first, while more than KEEP are in store.  pierce.lua at=X,Y [keep=40] [to=10] [n=12]
local kv,F,s=ARGS.kv,game.forces.player,game.surfaces.nauvis local X,Y=kv.at:match("(-?%d+),(-?%d+)") X,Y=tonumber(X),tonumber(Y) local to=tonumber(kv.to or 10)
local P,O="piercing-rounds-magazine","firearm-magazine" local have=0 for _,w in pairs(F.logistic_networks.nauvis or {}) do have=have+w.get_item_count(P) end for _,e in pairs(s.find_entities_filtered{type="item-request-proxy"}) do for _,m in pairs(e.insert_plan) do if m.id.name==P then have=have-to end end end have=have-tonumber(kv.keep or 40)
local c={} for _,e in pairs(s.find_entities_filtered{name="gun-turret",force=F}) do local i=e.get_inventory(1) if i[1].valid_for_read and i[1].name==O and not e.item_request_proxy and not e.to_be_deconstructed() then c[#c+1]={(e.position.x-X)^2+(e.position.y-Y)^2,e} end end
table.sort(c,function(a,b) return a[1]<b[1] end) local n=0
for _,q in ipairs(c) do if have<to or n>=tonumber(kv.n or 12) then break end local e=q[2] have=have-to n=n+1
  s.create_entity{name="item-request-proxy",position=e.position,force=F,target=e,modules={{id={name=P},items={in_inventory={{inventory=1,stack=0,count=to}}}}},removal_plan={{id={name=O},items={in_inventory={{inventory=1,stack=0,count=e.get_inventory(1).get_item_count()}}}}}} end
rcon.print("P "..n.." turrets change rounds, "..#c.." had plain ones")
