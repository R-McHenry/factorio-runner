-- the gun turrets in a box
local a,b,c,d=ARGS.kv.box:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name="gun-turret",force="player",area={{tonumber(a),tonumber(b)},{tonumber(c)+1,tonumber(d)+1}}}) do o[#o+1]=math.floor(e.position.x)..","..math.floor(e.position.y) end rcon.print(table.concat(o," "))
