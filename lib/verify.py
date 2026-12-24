"""every part of every block against what stands: missing, or standing the wrong way.  verify.py [i j ...] [fix]"""
from city import *; from g import *; import json, sys
PHASE_=[(i,j) for i in range(BOX[0]+1) for j in range(BOX[1]+1)]
def verify(g, c, fix=False):
    b=PLAN[c][1](*c); E_=[]
    for e in b.L.ents:
        d=e.get('direction',0); n=e['name']
        if n=='roboport' or 'pole' in n: continue
        E_.append((n,e['position']['x'],e['position']['y'],d,e.get('type') or '',e.get('recipe') or ''))
    out=[]
    for k in range(0,len(E_),500):
        r=g.lua(("local FIX=true " if fix else "local FIX=false ")+"""local s=game.surfaces.nauvis local o={} for _,e in pairs(helpers.json_to_table('%s')) do local q=s.find_entity(e[1],{e[2],e[3]}) local t=q and q.valid and q.type or ''
 if not q then local w='' for _,z in pairs(s.find_entities_filtered{area={{e[2]-.3,e[3]-.3},{e[2]+.3,e[3]+.3}}}) do if z.force.name=='player' or z.type=='simple-entity' then w=w..z.name..' ' if FIX and (z.name=='gun-turret' or z.type=='electric-pole' or z.name=='roboport') then z.order_deconstruction('player') end end end o[#o+1]=e[1]..' '..e[2]..','..e[3]..' missing, there: '..w
 elseif (t=='transport-belt' or t=='inserter' or t=='splitter' or t=='underground-belt') and (q.direction~=e[4] or t=='underground-belt' and q.belt_to_ground_type~=e[5]) then o[#o+1]=e[1]..' '..e[2]..','..e[3]..' turned '..q.direction..' drawn '..e[4]..' '..e[5] %s
 elseif t=='assembling-machine' and e[6]~='' and (not q.get_recipe() or q.get_recipe().name~=e[6]) then o[#o+1]=e[1]..' '..e[2]..','..e[3]..' recipe '..e[6] %s end end rcon.print(table.concat(o,'\\n'))"""%(json.dumps(E_[k:k+500]),*(("if t~='underground-belt' then q.direction=e[4] else q.rotate() end","q.set_recipe(e[6])") if fix else ('',''))))
        out+=[l for l in r.split('\n') if l]
    return out
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x!='fix']; n=list(map(int,a)); g=main()
    for c in list(zip(n[::2],n[1::2])) or sorted(q for q in PLAN if q in PHASE_):
        o=verify(g,c,'fix' in sys.argv); print(c,PLAN[c][0],len(o),o[:12])
