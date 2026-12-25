-- The Swift's turrets ran dry in flight with 347 rounds still in the hub: one plain hand gives 0.8 rounds a second. The hands that feed turrets become fast ones, out of the hub's stock
-- (an ordinary upgrade order; the hub does it). ARGS on=PLATFORM
for _,p in pairs(game.forces.player.platforms) do if p.name==ARGS.kv.on then local n,d=0,0 for _,i in pairs(p.surface.find_entities_filtered{type="inserter"}) do local t=i.drop_target
 if t and t.name=="gun-turret" then if i.name=="inserter" then i.order_upgrade{target="fast-inserter",force=i.force} n=n+1 else d=d+1 end end end
 rcon.print("ordered "..n.." fast already "..d.." in the hub "..p.hub.get_item_count("fast-inserter")) end end
