-- The spider keeps the trash orders it was given at home: its builders went from the trunk into its own trash. Orders off, goods back into the trunk. ARGS on=SURFACE
for _,sp in pairs(game.surfaces[ARGS.kv.on].find_entities_filtered{name="spidertron"}) do local lp=sp.get_requester_point() if lp then lp.trash_not_requested=false for _,sec in pairs(lp.sections) do for i=1,sec.filters_count do sec.clear_slot(i) end end end
 local a,b=sp.get_inventory(defines.inventory.spider_trash),sp.get_inventory(defines.inventory.spider_trunk)
 for _,c in pairs(a.get_contents()) do local st={name=c.name,count=c.count,quality=c.quality} local d=b.insert(st) if d>0 then st.count=d a.remove(st) end end rcon.print("trash cleared") end
