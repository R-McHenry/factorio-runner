-- BENCH ONLY: ARGS mags=N speed=S
for _,p in pairs(game.forces.player.platforms) do local h=p.hub.get_inventory(defines.inventory.hub_main) h.insert{name='firearm-magazine',count=tonumber(ARGS.kv.mags)} for _,e in pairs(p.surface.find_entities_filtered{name='pump'}) do local b=e.get_control_behavior() local c=b.circuit_condition c.constant=tonumber(ARGS.kv.speed) b.circuit_condition=c end end
