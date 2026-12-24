-- where an agricultural tower finds the most natural ground: words TILE PLANT X0,Y0,X1,Y1
local s=game.surfaces.gleba local w=ARGS.words local a,b,c,d=w[2]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") a,b,c,d=tonumber(a),tonumber(b),tonumber(c),tonumber(d)
local soil={} for _,t in pairs(s.find_tiles_filtered{name=w[1],area={{a-12,b-12},{c+12,d+12}}}) do soil[t.position.x..","..t.position.y]=true end
local L={} for x=a,c do for y=b,d do local n=0 for i=-3,3 do for j=-3,3 do if (i~=0 or j~=0) and soil[(x+3*i)..","..(y+3*j)] then n=n+1 end end end
 if n>=tonumber(w[3] or 20) then local ok=true for i=-1,1 do for j=-1,1 do local t=s.get_tile(x+i,y+j) if t.collides_with("water_tile") or t.name:sub(1,7)=="wetland" then ok=false end end end if ok then L[#L+1]={n,x,y} end end end end
table.sort(L,function(p,q) return p[1]>q[1] end) local o={} for i=1,math.min(14,#L) do o[i]=L[i][1].."@"..L[i][2]..","..L[i][3] end rcon.print(table.concat(o,"  "))
