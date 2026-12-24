local s=game.surfaces.nauvis local x0,y0,x1,y1=-320,-320,360,330 if ARGS and ARGS.words[4] then x0,y0,x1,y1=table.unpack(ARGS.words) end local g={}
for _,e in pairs(s.find_entities_filtered{force="enemy",type={"unit-spawner","turret"},area={{tonumber(x0),tonumber(y0)},{tonumber(x1),tonumber(y1)}}}) do local k=math.floor(e.position.x/24)..","..math.floor(e.position.y/24) local r=g[k] or {x=0,y=0,n=0,k={}} r.x=r.x+e.position.x r.y=r.y+e.position.y r.n=r.n+1 r.k[e.name]=(r.k[e.name] or 0)+1 g[k]=r end
for _,r in pairs(g) do rcon.print(string.format("%.0f,%.0f ",r.x/r.n,r.y/r.n)..serpent.line(r.k,{comment=false})) end
rcon.print("evolution "..game.forces.enemy.get_evolution_factor(s))
