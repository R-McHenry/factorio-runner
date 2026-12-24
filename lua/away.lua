-- Turrets with no nest or worm within FAR cells are ordered back to store, but for those in KEEP boxes.  away.lua box=X0,Y0,X1,Y1 [far=40]
local kv,F,s=ARGS.kv,game.forces.player,game.surfaces.nauvis local a,b,c,d=kv.box:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") local far=tonumber(kv.far or 0) local n=0
for _,e in pairs(s.find_entities_filtered{name="gun-turret",force=F,area={{tonumber(a),tonumber(b)},{tonumber(c),tonumber(d)}}}) do if far==0 or s.count_entities_filtered{type={"unit-spawner","turret"},force="enemy",position=e.position,radius=far}==0 then e.order_deconstruction(F) n=n+1 end end
rcon.print(n.." turrets ordered back")
