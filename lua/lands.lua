-- whose land is whose: demolishers by letter with position and health, and the chunks x0 y0 x1 y1 (in chunks)
local s=game.surfaces.vulcanus local L,n={},0 for _,u in pairs(s.get_segmented_units()) do n=n+1 L[u.unit_number]=string.char(64+n) local p=u.segments[1].position rcon.print(string.char(64+n).." "..u.prototype.name.." "..math.floor(p.x)..","..math.floor(p.y).." "..math.floor(u.health)) end
local w={} for i,v in pairs(ARGS.words) do w[i]=tonumber(v) end
for y=w[2],w[4] do local l={} for x=w[1],w[3] do local t=s.get_territory_for_chunk({x,y}) local u=t and t.get_segmented_units()[1] l[#l+1]=not s.is_chunk_generated({x,y}) and " " or (not t and "." or (u and L[u.unit_number] or "?")) end rcon.print(string.format("%5d ",y*32)..table.concat(l)) end
