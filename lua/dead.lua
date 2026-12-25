-- chests whose request section is switched off: on=
for _,e in pairs(game.surfaces[ARGS.kv.on].find_entities_filtered{type="logistic-container",force="player"}) do if e.prototype.logistic_mode=="requester" then for _,c in pairs(e.get_logistic_sections().sections) do if not c.active then rcon.print(e.position.x..","..e.position.y) end end end end
