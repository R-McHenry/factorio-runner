-- bench only: technologies as far as the real run's (planets' own trigger studies left open), a platform over vulcanus with the kit
local f = game.forces.player
for _, t in pairs(f.technologies) do local ok = true for _, i in pairs(t.research_unit_ingredients) do if not ({["automation-science-pack"]=1,["logistic-science-pack"]=1,["chemical-science-pack"]=1,["space-science-pack"]=1})[i.name] then ok = false end end
  if ok and (not t.prototype.research_trigger or ({["steam-power"]=1,["electronics"]=1,["oil-processing"]=1,["uranium-processing"]=1,["space-platform"]=1,["space-science-pack"]=1,["electric-mining-drill"]=1,["automation-science-pack"]=1})[t.name]) then t.researched = true end end
local p = f.create_space_platform{name = "ship", planet = ARGS.kv.planet, starter_pack = "space-platform-starter-pack"} p.apply_starter_pack()
local inv = p.hub.get_inventory(defines.inventory.hub_main)
for n, c in pairs(ARGS.kv) do if prototypes.item[n] then local k = inv.insert{name = n, count = tonumber(c)} if k < tonumber(c) then rcon.print("no room for " .. n .. " " .. k) end end end
rcon.print("kit in, free slots " .. inv.count_empty_stacks())
