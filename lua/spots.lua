-- every spawner and worm in a box, one by one
local a,b,c,d=ARGS.kv.box:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") local o={}
for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force="enemy",type={"unit-spawner","turret"},area={{tonumber(a),tonumber(b)},{tonumber(c),tonumber(d)}}}) do o[#o+1]=(e.type=="turret" and e.name or e.name:sub(1,1).."S").." "..math.floor(e.position.x)..","..math.floor(e.position.y).." hp"..math.floor(e.health) end table.sort(o) rcon.print(#o.." "..table.concat(o,"; "))
