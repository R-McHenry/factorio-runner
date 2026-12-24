-- nests.lua X,Y R: spawners and worms within R of X,Y, nearest first
local a,b=ARGS.words[1]:match("(-?%d+),(-?%d+)") a,b=tonumber(a),tonumber(b) local R=tonumber(ARGS.words[2] or 200)
local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force="enemy",type={"unit-spawner","turret"},position={a,b},radius=R}) do o[#o+1]={math.floor(((e.position.x-a)^2+(e.position.y-b)^2)^0.5),e.name.." "..math.floor(e.position.x)..","..math.floor(e.position.y)} end
table.sort(o,function(p,q) return p[1]<q[1] end) local s={} for i=1,math.min(#o,40) do s[i]=o[i][1]..": "..o[i][2] end rcon.print(table.concat(s,"\n"))
