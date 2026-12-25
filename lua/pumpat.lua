-- where an offshore pump may stand on a surface, nearest a point first. ARGS SURFACE X,Y RADIUS
local s=game.surfaces[ARGS.words[1]] local X,Y=ARGS.words[2]:match("(-?%d+),(-?%d+)") X,Y=tonumber(X),tonumber(Y) local R=tonumber(ARGS.words[3] or 60) local o={}
for y=Y-R,Y+R do for x=X-R,X+R do for _,d in pairs{0,4,8,12} do if s.can_place_entity{name="offshore-pump",position={x+.5,y+.5},direction=d,force="player",build_check_type=defines.build_check_type.manual} then o[#o+1]={(x-X)^2+(y-Y)^2,x,y,d} end end end end
table.sort(o,function(a,b) return a[1]<b[1] end) rcon.print("places "..#o) for i=1,math.min(#o,25) do rcon.print(o[i][2]..","..o[i][3].." d"..o[i][4].." far "..math.floor(o[i][1]^.5)) end
