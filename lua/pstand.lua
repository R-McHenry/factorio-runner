-- pipes, by where they stand and how much crude each holds: x,y,name,dir,crude
local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name={"pipe","pipe-to-ground"},force="player"}) do local c=e.get_fluid_contents() local f="-" for n,v in pairs(c) do f=n:sub(1,5) end o[#o+1]=math.floor(e.position.x)..","..math.floor(e.position.y)..","..(e.name=="pipe" and "p" or "u")..e.direction..","..f end
rcon.print(table.concat(o," "))
