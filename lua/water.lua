local s=game.surfaces.nauvis
for y=-120,200,8 do local r={} for x=-160,240,8 do local n=0 for a=0,7,2 do for b=0,7,2 do local t=s.get_tile(x+a,y+b) if t.collides_with('water_tile') then n=n+1 end end end r[#r+1]=n==0 and '.' or n>=15 and '#' or 'o' end rcon.print(string.format('%5d ',y)..table.concat(r)) end
