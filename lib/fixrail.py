"""a pole, turret or port of ours that stands where a drawn rail is missing goes out; then the rail is laid again.  Also the stone siding."""
from city import *; from g import *; from cluster import *
g=main(); Y,B=make([(i,j) for i in range(BOX[0]+1) for j in range(BOX[1]+1)], box_segs(0,0,*BOX)); L=Y.out()
Z=Yard(); Z.station(*block(-1,1)['E'],'L stone+stone-brick'); O=Z.out(); n=0; bad=[]
for M in (L,O):
    E_=[(e['name'],e['position']['x'],e['position']['y'],e.get('direction',0)) for e in M.ents if e['name']!='big-electric-pole']
    for k in range(0,len(E_),400):
        r=g.lua("local s=game.surfaces.nauvis local n,b=0,'' for _,e in pairs(helpers.json_to_table('%s')) do if not s.find_entity(e[1],{e[2],e[3]}) then n=n+1 if not s.can_place_entity{name=e[1],position={e[2],e[3]},direction=e[4],force='player',build_check_type=defines.build_check_type.ghost_revive} then for _,q in pairs(s.find_entities_filtered{position={e[2],e[3]},radius=3,name={'medium-electric-pole','big-electric-pole','gun-turret','roboport','small-electric-pole'}}) do if math.max(math.abs(q.position.x-e[2]),math.abs(q.position.y-e[3]))<(q.name=='roboport' and 3 or q.name=='medium-electric-pole' and 1.6 or 2.6) then q.order_deconstruction('player') b=b..e[1]..' '..e[2]..','..e[3]..' '..q.name..'; ' end end end end end rcon.print(n..'|'..b)"%__import__('json').dumps(E_[k:k+400]))
        a,b=r.strip().split('|'); n+=int(a); bad.append(b)
print('missing',n,'blocked by',''.join(bad)); run(g,1,stop=False); print(L.paste(g)); print(O.paste(g)); run(g,1,stop=False)
