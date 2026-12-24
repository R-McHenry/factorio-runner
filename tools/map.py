"""map.py FOLDER X0 Y0 X1 Y1: what stands, a character a tile (~ water, * ore, ? ghost)"""
import sys
from g import G
g=G(sys.argv[1]); a=list(map(int,sys.argv[2:6]))
t=g.lua("""local S=game.surfaces.nauvis local A={{%d,%d},{%d,%d}} local m={} local function put(x,y,c) m[y]=m[y] or {} m[y][x]=c end
for _,t in pairs(S.find_tiles_filtered{area=A,collision_mask='water_tile'}) do put(t.position.x,t.position.y,'~') end
for _,e in pairs(S.find_entities_filtered{area=A}) do local c=e.type=='resource' and '*' or e.type=='entity-ghost' and '?' or e.type=='transport-belt' and ({[0]='^',[4]='>',[8]='v',[12]='<'})[e.direction] or e.type=='tree' and "'" or e.type:find('robot') and nil or (e.name:gsub('^%%w+%%-','') :sub(1,1)):upper()
 if e.type:find('robot') or e.type=='character' or e.type=='spider-vehicle' or e.type=='spider-leg' then c=nil end
 if c then local b=e.bounding_box for x=math.floor(b.left_top.x+.01),math.ceil(b.right_bottom.x-.01)-1 do for y=math.floor(b.left_top.y+.01),math.ceil(b.right_bottom.y-.01)-1 do if not (c=='*' and m[y] and m[y][x]) then put(x,y,c) end end end end end
local o={} for y=%d,%d do local r={} for x=%d,%d do r[#r+1]=m[y] and m[y][x] or '.' end o[#o+1]=string.format('%%4d ',y)..table.concat(r) end rcon.print(table.concat(o,'\\n'))"""%(a[0],a[1],a[2],a[3],a[1],a[3]-1,a[0],a[2]-1))
print("     x from",a[0]);print(t)
