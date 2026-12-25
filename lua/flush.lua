-- the player's flush button: empties the line a pipe belongs to: on= at=x,y
local x,y=ARGS.kv.at:match("([^,]+),([^,]+)") for _,e in pairs(game.surfaces[ARGS.kv.on].find_entities_filtered{position={tonumber(x)+0.5,tonumber(y)+0.5},radius=0.4,type={"pipe","pipe-to-ground"}}) do rcon.print(serpent.line(e.get_fluid_contents())) e.clear_fluid_inside() rcon.print(e.name.." flushed") end
