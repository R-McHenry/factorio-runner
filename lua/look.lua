-- tiles and things in a box. ARGS SURFACE x0,y0,x1,y1
local s=game.surfaces[ARGS.words[1]] local a,b,c,d=ARGS.words[2]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") a,b,c,d=tonumber(a),tonumber(b),tonumber(c),tonumber(d)
for y=b,d do local l={} for x=a,c do local t=s.get_tile(x,y).name l[#l+1]=t:find("deep") and "D" or t:find("oil") and "~" or t:find("fulgoran") and "." or "?" end rcon.print(string.format("%5d ",y)..table.concat(l)) end
for _,e in pairs(s.find_entities_filtered{area={{a,b},{c+1,d+1}}}) do rcon.print((e.type=="entity-ghost" and "ghost "..e.ghost_name or e.name).." "..e.position.x..","..e.position.y.." d"..e.direction) end
