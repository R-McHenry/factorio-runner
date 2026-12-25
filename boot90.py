# from b82n3 (quiet, iron field off): the western block of guns finished first, then ports, field and packs
# from b81a: the chests and poles for the new benches, then rounds, red and green packs from them
from fac import S as S_
LIB3=True; s_=open('boot81.py').read(); exec(s_[:s_.index("clear(); take()\nents")]); T0=g.tick
clear(); old=shop.p; n9=lambda n:int(g.lua(f"rcon.print(s.count_entities_filtered{{area={{{{31,30}},{{43,45}}}},name='{n}'}})"))
for x,y in NEW: w.put('assembling-machine-1',x,y); w.ins(x+1,y+3,S_); w.put('passive-provider-chest',x+1,y+4)
for y in (33,38,43):
    for x in (34,38): w.put('small-electric-pole',x,y)
DROP=near
new=Shop(g,NEW); new.pull=shop.pull; new.raws=shop.raws

def spots(cx,cy,n,R=16):
    """free two by two places nearest to a point, a tile of way between them, inside the robots' reach"""
    a=g.lua(f"local o={{}} for y={cy-R},{cy+R},3 do for x={cx-R},{cx+R},3 do if s.can_place_entity{{name='gun-turret',position={{x,y}},force=f}} and s.count_entities_filtered{{area={{{{x-1,y-1}},{{x+1,y+1}}}}}}==0 and #s.find_logistic_networks_by_construction_area({{x,y}},f)>0 then o[#o+1]=x..','..y end end end rcon.print(table.concat(o,';'))")
    L=[tuple(map(int,q.split(','))) for q in a.split(';') if q]; out=[]
    for x,y in sorted(L,key=lambda q:(q[0]-cx)**2+(q[1]-cy)**2):
        try: w.put('gun-turret',x-1,y-1); out.append((x,y))
        except ValueError: pass
        if len(out)==n: break
    return out
g.lua("for _,p in pairs(s.find_entities_filtered{type='item-request-proxy',area={{128,50},{164,68}}}) do p.destroy() end")
A=spots(-18,40,18)+spots(-18,8,12); g.say('west',A)
WB=[{'n':'gun-turret','x':x,'y':y,'d':0} for x,y in A]
def west():
    alive=set(g.lua("local o={} for _,p in pairs{"+','.join(f"{{{x},{y}}}" for x,y in A)+"} do if s.find_entity('gun-turret',p) then o[#o+1]=p[1]..','..p[2] end end rcon.print(table.concat(o,';'))").split(';'))
    g.build([e for e in WB if f"{e['x']},{e['y']}" not in alive and g.stock().get('gun-turret',0)>0]); return len(alive-{''})
DROP=far
for q_ in range(6):
    n_=west(); g.say('west guns',n_,{q:g.stock().get(q,0) for q in('gun-turret','piercing-rounds-magazine','firearm-magazine','iron-plate')})
    if n_>=24: break
    new.make({'gun-turret':min(16,30-n_),'firearm-magazine':100},limit=150); west(); g.run(20); st()
new.make({'piercing-rounds-magazine':120},limit=100); pierce(); DROP=near
g.say('west guns',west(),'piercing',g.stock().get('piercing-rounds-magazine')); g.save('b90a')
k=0
while k<int(os.environ.get('TURNS','12')):
    k+=1; t=g.tick; S=g.stock(); w_={'pipe':20,'roboport':1 if k%3==0 else 0,'splitter':2,'firearm-magazine':150 if k<3 else 300}
    if k>1: w_.update({'gun-turret':15,'piercing-rounds-magazine':150,'underground-belt':4,'pipe-to-ground':4,'small-electric-pole':30}); g.stock().get('iron-plate',0)>2500 and w_.update({'automation-science-pack':84,'logistic-science-pack':84})
    pass
    new.make({q:v for q,v in w_.items() if v},limit=200); S=g.stock()
    for q in('automation-science-pack','logistic-science-pack'):
        if S.get(q,0)>=21: labpacks(g,q,S[q]//21*21)
    if g.stock().get('space-science-pack',0)>200 and k%4==1: labpacks(g,'space-science-pack',105)
    lack,m=fix(); print('west',west(),'pierced',pierce(),flush=True); k<3 and print('ports',sorted((round(e['x']),round(e['y'])) for e in missing() if e['n']=='roboport'),Counter((e['n'],e['x']//60*60,e['y']//60*60) for e in missing()).most_common(14)); print('lack',dict(lack),g.power(),flush=True); c_=g.stock().get('construction-robot',0); c_ and g.carry('construction-robot',min(25,c_),91,-15)
    st(); queue(); g.run(20); S=g.stock()
    g.say(k,'min',round((g.tick-t)/3600,1),'gone',sum(m.values()),g.queue(),{q:S.get(q,0) for q in('firearm-magazine','automation-science-pack','logistic-science-pack','iron-plate','inserter','small-electric-pole')},'silo',g.lua("rcon.print(#s.find_entities_filtered{name='rocket-silo',force=f}..' guns '..#s.find_entities_filtered{name='gun-turret',force=f})")); g.save('b90n'+str(k))
g.save('b90')
