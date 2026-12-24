-- orders out every volcanic rock within the spider's reach (its robots carry them off): ARGS [r=20]; says what ore the trunk holds
for _,e in pairs(game.surfaces.vulcanus.find_entities_filtered{name="spidertron"}) do local n=0
 for _,r in pairs(e.surface.find_entities_filtered{position=e.position,radius=tonumber(ARGS.kv.r or 20),name={"huge-volcanic-rock","big-volcanic-rock","big-volcanic-rock-hot","huge-volcanic-rock-hot"}}) do if not r.to_be_deconstructed("player") then r.order_deconstruction("player") n=n+1 end end
 local t=e.get_inventory(defines.inventory.spider_trunk) rcon.print("at "..math.floor(e.position.x)..","..math.floor(e.position.y).." ordered "..n.." rocks; tungsten ore "..t.get_item_count("tungsten-ore").." free slots "..t.count_empty_stacks()) end
