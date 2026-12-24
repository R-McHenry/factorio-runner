"""What stands and what the ground is, a letter a tile step: lab/ground.py x0 y0 x1 y1 [step] [folder]"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from gm import G
a = [int(v) for v in sys.argv[1:5]]; st = int(sys.argv[5]) if len(sys.argv) > 5 else 2; f = sys.argv[6] if len(sys.argv) > 6 else ".game/main"
print(G(f).lua(f"""local S=game.surfaces.nauvis local out={{}} for y={a[1]},{a[3]},{st} do local l={{}} for x={a[0]},{a[2]},{st} do local A={{{{x,y}},{{x+{st},y+{st}}}}} local c='.'
local ch=S.is_chunk_generated{{math.floor(x/32),math.floor(y/32)}} if not ch then c='?' else
if S.count_tiles_filtered{{area=A,collision_mask='water_tile'}}>0 then c='~' end
local r=S.find_entities_filtered{{area=A,type='resource',limit=1}}[1] if r then c=({{['iron-ore']='i',['copper-ore']='c',coal='k',stone='s',['crude-oil']='O',['uranium-ore']='u'}})[r.name] or 'r' end
if S.count_entities_filtered{{area=A,type='cliff'}}>0 then c='^' end
local e=S.find_entities_filtered{{area=A,force='player',limit=1}}[1] if e then local t=e.type c=(t:find('rail') or t=='train-stop') and '#' or t=='transport-belt' and '=' or t=='electric-pole' and '+' or t=='logistic-container' and 'L' or t=='assembling-machine' and 'A' or t=='furnace' and 'F' or t=='mining-drill' and 'D' or t=='roboport' and 'P' or 'x' end end l[#l+1]=c end out[#out+1]=string.format('%5d ',y)..table.concat(l) end rcon.print(table.concat(out,'\\n'))"""))
