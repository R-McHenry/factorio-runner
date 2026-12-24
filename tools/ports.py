"""ports.py FOLDER [SURFACE]: roboports on a coarse map, a character for 16 tiles (# port, ~ water, * ore, x enemy nest)"""
import sys
from g import G
g = G(sys.argv[1]); s = sys.argv[2] if len(sys.argv) > 2 else "nauvis"
print(g.lua("""local S=game.surfaces['%s'] local m,b={},{0,0,0,0} for _,e in pairs(S.find_entities_filtered{name='roboport',force='player'}) do local x,y=math.floor(e.position.x/16),math.floor(e.position.y/16) m[x..','..y]='#' b={math.min(b[1],x),math.min(b[2],y),math.max(b[3],x),math.max(b[4],y)} end
local o={'from '..(b[1]-4)*16 ..','..(b[2]-4)*16} for y=b[2]-4,b[4]+4 do local r='' for x=b[1]-4,b[3]+4 do local c=m[x..','..y] if not c then local a={{x*16,y*16},{x*16+16,y*16+16}} local t=S.get_tile(x*16+8,y*16+8) c=(not t.valid) and ' ' or t.collides_with('water_tile') and '~' or S.count_entities_filtered{type='unit-spawner',area=a,limit=1}>0 and 'x' or S.count_entities_filtered{type='resource',area=a,limit=1}>0 and '*' or '.' end r=r..c end o[#o+1]=r end rcon.print(table.concat(o,'\\n'))""" % s))
