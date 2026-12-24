"""Room for more depots on the outer side of the ring street: which sides are free of everything that stands"""
import sys; sys.path[:0]=['challenge/lib','challenge','.']
from city import *; from g import *
g=main(); P,C=stands(g); R=[]
S=[(i,BOX[1]+1,'N') for i in range(BOX[0]+1)]+[(-1,j,'E') for j in range(BOX[1]+1)]+[(BOX[0]+1,j,'W') for j in range(BOX[1]+1)]
MINE=json.load(open('challenge/reserved.json')) if 0 else None
real=set(tuple(c) for c in json.loads(g.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player',area={{100,-110},{650,430}}}) do if not e.name:find('robot') and not e.type:find('locomotive') and e.type~='cargo-wagon' and not e.type:find('rail') then local b=e.bounding_box for x=math.floor(b.left_top.x+.1),math.ceil(b.right_bottom.x-.1)-1 do for y=math.floor(b.left_top.y+.1),math.ceil(b.right_bottom.y-.1)-1 do o[#o+1]={x,y} end end end end rcon.print(helpers.table_to_json(o))")))
for i,j,s in S:
    sd=block(i,j)[s]; Y=Yard(); 
    for q in segs(): Y.seg(*q)
    if sd[:3] not in Y.segs: continue
    st=Y.station(*sd,'Depot'); o={k for k,v in Y.out().occ.items() if 'pole' not in str(v)}
    hit=[k for k in o if k in real]; print((i,j,s),len(hit),hit[:4]); 
    if not hit: R.append((i,j,s))
print(R)
