local s=game.surfaces[1]
for _,e in pairs(s.find_entities_filtered{type={"locomotive","cargo-wagon"}}) do rcon.print(e.name.." "..math.floor(e.position.x)..","..math.floor(e.position.y).." dec "..tostring(e.to_be_deconstructed()).." st "..e.train.state.." n "..#e.train.carriages) end
