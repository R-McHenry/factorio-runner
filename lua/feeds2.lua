-- The Swift's two collectors: left metal, right whichever of carbon and ice the hub has less of (fuel needs both). A collector keeps what it holds, so what is not wanted is lifted out and thrown away
-- through the hub's trash. Said again and again. ARGS on=PLATFORM
for _,p in pairs(game.forces.player.platforms) do if p.name==ARGS.kv.on then local s=p.surface local h=p.hub local c,i=h.get_item_count("carbon"),h.get_item_count("ice") local want=(c<i) and "carbonic-asteroid-chunk" or "oxide-asteroid-chunk" local other=(c<i) and "oxide-asteroid-chunk" or "carbonic-asteroid-chunk"
 local r for _,e in pairs(s.find_entities_filtered{type="asteroid-collector"}) do if e.position.x>0 then r=e end end r.set_filter(1,want)
 local inv,tr=r.get_inventory(1),h.get_inventory(defines.inventory.hub_trash)
 local function lim(y,n) local a=s.find_entities_filtered{type="inserter",position={4.5,y}}[1] local b=a.get_control_behavior() local k=b.circuit_condition k.fulfilled=nil k.constant=n b.circuit_condition=k end
 lim(-2.5,want=="carbonic-asteroid-chunk" and 5 or (inv.get_item_count("oxide-asteroid-chunk")>4 and 10 or 1)) lim(-1.5,want=="oxide-asteroid-chunk" and 5 or (inv.get_item_count("oxide-asteroid-chunk")>4 and 10 or 1))
 if inv.get_item_count(other)>4 then local a,b=h.get_inventory(defines.inventory.hub_main),tr local n=a.get_item_count(other) if n>2 then local d=b.insert{name=other,count=n-2} if d>0 then a.remove{name=other,count=d} end end end
 rcon.print("wants "..want.." carbon "..c.." ice "..i.." right "..serpent.line(inv.get_contents()).." mags "..h.get_item_count("firearm-magazine").." st "..p.state) end end
