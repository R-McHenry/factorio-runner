-- the upgrade planner: up to N of FROM in a box become TO, while the store has them.  upg.lua box=X0,Y0,X1,Y1 from=A to=B [keep=0]
local kv,F,s=ARGS.kv,game.forces.player,game.surfaces.nauvis local a,b,c,d=kv.box:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") local have=-tonumber(kv.keep or 0)
for _,w in pairs(F.logistic_networks.nauvis or {}) do have=have+w.get_item_count(kv.to) end local n,l=0,0
for _,g in pairs(s.find_entities_filtered{name="entity-ghost",force=F}) do if g.ghost_name==kv.to then have=0 end end      -- new machines first
for _,e in pairs(s.find_entities_filtered{name=kv.from,force=F,area={{tonumber(a),tonumber(b)},{tonumber(c)+1,tonumber(d)+1}}}) do if e.to_be_upgraded() then have=have-1 end end
for _,e in pairs(s.find_entities_filtered{name=kv.from,force=F,area={{tonumber(a),tonumber(b)},{tonumber(c)+1,tonumber(d)+1}}}) do if not e.to_be_upgraded() then if have>0 then e.order_upgrade{target=kv.to,force=F} have=have-1 n=n+1 else l=l+1 end end end
rcon.print("U "..n.." ordered up, "..l.." left")
