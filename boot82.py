# from b81a: the chests and poles for the new benches, then rounds, red and green packs from them
LIB3=True; s_=open('boot81.py').read(); exec(s_[:s_.index("shop.make({'passive")]); T0=g.tick
old=shop.p; n9=lambda n:int(g.lua(f"rcon.print(s.count_entities_filtered{{area={{{{31,30}},{{43,45}}}},name='{n}'}})"))
for _ in range(4):
    if n9('passive-provider-chest')==9 and n9('small-electric-pole')==6: break
    S=g.stock(); w_={}
    if n9('small-electric-pole')<6: w_['small-electric-pole']=12
    c=n9('passive-provider-chest')
    if c<9: w_['passive-provider-chest']=9-c
    shop.make(w_,limit=400); g.run(60); g.say('stands',c,n9('small-electric-pole'),{q:g.stock().get(q,0) for q in('steel-chest','wood','copper-cable','passive-provider-chest','small-electric-pole')})
g.save('b82a')
new=Shop(g,NEW); new.pull=shop.pull; new.raws=shop.raws
k=0
while k<int(os.environ.get('TURNS','12')):
    k+=1; t=g.tick; S=g.stock(); w_={'firearm-magazine':300}
    if k>1: w_.update({'automation-science-pack':110,'logistic-science-pack':110})
    if k%3==0: w_.update({'gun-turret':6,'small-electric-pole':20})
    new.make(w_,limit=300); S=g.stock()
    for q in('automation-science-pack','logistic-science-pack'):
        if S.get(q,0)>=21: labpacks(g,q,S[q]//21*21)
    if g.stock().get('space-science-pack',0)>200 and k%4==1: labpacks(g,'space-science-pack',105)
    lack,m=fix(); c_=g.stock().get('construction-robot',0); c_ and g.carry('construction-robot',min(25,c_),91,-15)
    st(); queue(); g.run(20); S=g.stock()
    g.say(k,'min',round((g.tick-t)/3600,1),'gone',sum(m.values()),g.queue(),{q:S.get(q,0) for q in('firearm-magazine','automation-science-pack','logistic-science-pack','iron-plate','inserter','small-electric-pole')},'silo',g.lua("rcon.print(#s.find_entities_filtered{name='rocket-silo',force=f}..' guns '..#s.find_entities_filtered{name='gun-turret',force=f})")); g.save('b82n'+str(k))
g.save('b82')
