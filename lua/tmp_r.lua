for _,s in pairs(game.surfaces) do for _,e in pairs(s.find_entities_filtered{name={'spidertron','cargo-pod','cargo-pod-container','item-on-ground'}}) do rcon.print(s.name..' '..e.name..' '..e.position.x..','..e.position.y) end end
rcon.print(tostring(game.surfaces.nauvis and #game.surfaces.nauvis.find_entities_filtered{force='player'}))
