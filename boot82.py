# from b81a: the chests and poles for the new benches, then rounds, red and green packs from them
from fac import S as S_
LIB3=True; s_=open('boot81.py').read(); exec(s_[:s_.index("clear(); take()\nents")]); T0=g.tick
clear(); old=shop.p; n9=lambda n:int(g.lua(f"rcon.print(s.count_entities_filtered{{area={{{{31,30}},{{43,45}}}},name='{n}'}})"))
for x,y in NEW: w.put('assembling-machine-1',x,y); w.ins(x+1,y+3,S_); w.put('passive-provider-chest',x+1,y+4)
for y in (33,38,43):
    for x in (34,38): w.put('small-electric-pole',x,y)
def leaves(n):
    '''poles at the end of a wire that feed nothing come down'''
    return g.lua("local n=0 for _,e in pairs(s.find_entities_filtered{type='electric-pole',name='small-electric-pole',force=f}) do if n<%d and not(e.position.x>30 and e.position.x<45 and e.position.y>29 and e.position.y<46) then local c=e.get_wire_connector(defines.wire_connector_id.pole_copper,true) local p=e.position local u=0 for _,z in pairs(s.find_entities_filtered{area={{p.x-2.5,p.y-2.5},{p.x+2.5,p.y+2.5}},force=f}) do if z.type~='electric-pole' and z.type~='transport-belt' and z.type~='construction-robot' and z.type~='pipe' and z.type~='underground-belt' then u=u+1 end end local L=#s.find_entities_filtered{type='construction-robot',position=p,radius=1} if u==0 and c.connection_count<=1 and #s.find_logistic_networks_by_construction_area(p,f)>0 then n=n+1 e.order_deconstruction(f) end end end rcon.print(n)"%n)
for _ in range(6):
    p=n9('small-electric-pole')
    if p>=6: break
    g.say('poles stand',p,'leaves taken',leaves(8)); g.run(90)
fix(); g.run(60); g.say('stands',n9('passive-provider-chest'),n9('small-electric-pole'),g.lua("local o='' for _,e in pairs(s.find_entities_filtered{area={{31,30},{43,45}},name='assembling-machine-1'}) do o=o..math.floor(e.energy)..' ' end rcon.print(o)"))
g.save('b82a')
new=Shop(g,NEW); new.pull=shop.pull; new.raws=shop.raws
k=0
while k<int(os.environ.get('TURNS','12')):
    k+=1; t=g.tick; S=g.stock(); w_={'pipe':20,'firearm-magazine':150 if k<3 else 300}
    if k>1: w_.update({'automation-science-pack':110,'logistic-science-pack':110})
    if k%3==0: w_.update({'gun-turret':6,'small-electric-pole':20})
    new.make(w_,limit=200); S=g.stock()
    for q in('automation-science-pack','logistic-science-pack'):
        if S.get(q,0)>=21: labpacks(g,q,S[q]//21*21)
    if g.stock().get('space-science-pack',0)>200 and k%4==1: labpacks(g,'space-science-pack',105)
    lack,m=fix(); print('lack',dict(lack),g.power(),flush=True); c_=g.stock().get('construction-robot',0); c_ and g.carry('construction-robot',min(25,c_),91,-15)
    st(); queue(); g.run(20); S=g.stock()
    g.say(k,'min',round((g.tick-t)/3600,1),'gone',sum(m.values()),g.queue(),{q:S.get(q,0) for q in('firearm-magazine','automation-science-pack','logistic-science-pack','iron-plate','inserter','small-electric-pole')},'silo',g.lua("rcon.print(#s.find_entities_filtered{name='rocket-silo',force=f}..' guns '..#s.find_entities_filtered{name='gun-turret',force=f})")); g.save('b82n'+str(k))
g.save('b82')
