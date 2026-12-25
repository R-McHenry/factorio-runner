# from b84n3: the iron field switched off again at 4,700 plates; western guns first, then packs
# from b81a: the chests and poles for the new benches, then rounds, red and green packs from them
from fac import S as S_
LIB3=True; s_=open('boot81.py').read(); exec(s_[:s_.index("clear(); take()\nents")]); T0=g.tick
clear(); old=shop.p; n9=lambda n:int(g.lua(f"rcon.print(s.count_entities_filtered{{area={{{{31,30}},{{43,45}}}},name='{n}'}})"))
for x,y in NEW: w.put('assembling-machine-1',x,y); w.ins(x+1,y+3,S_); w.put('passive-provider-chest',x+1,y+4)
for y in (33,38,43):
    for x in (34,38): w.put('small-electric-pole',x,y)
DROP=far
g.say('field off',g.lua("local n=0 for _,e in pairs(s.find_entities_filtered{name='electric-mining-drill',area={{262,-120},{360,-30}},force=f}) do n=n+1 e.order_deconstruction(f) end rcon.print(n)"))
_f=open('boot49.py').read(); _f=_f[_f.index('def fix():'):_f.index("if __name__=='__main__'")]; exec(_f.replace("(e['x']-226)**2+(e['y']-12)**2","(e['x']-5)**2+(e['y']-35)**2"))
WEST=[(x,y) for x,y in ((-14,30),(-14,36),(-14,48),(-14,54))]
new=Shop(g,NEW); new.pull=shop.pull; new.raws=shop.raws
k=0
while k<int(os.environ.get('TURNS','12')):
    k+=1; t=g.tick; S=g.stock(); w_={'pipe':20,'roboport':2 if k>2 else 0,'splitter':2,'firearm-magazine':150 if k<3 else 300}
    if k==1: w_={'gun-turret':40}
    if k>1: w_.update({'gun-turret':25,'underground-belt':4,'pipe-to-ground':4,'small-electric-pole':30}); g.stock().get('iron-plate',0)>2500 and w_.update({'automation-science-pack':84,'logistic-science-pack':84})
    pass
    new.make({q:v for q,v in w_.items() if v},limit=150 if k==1 else 200); S=g.stock()
    for q in('automation-science-pack','logistic-science-pack'):
        if S.get(q,0)>=21: labpacks(g,q,S[q]//21*21)
    if g.stock().get('space-science-pack',0)>200 and k%4==1: labpacks(g,'space-science-pack',105)
    lack,m=fix(); k<3 and print('ports',sorted((round(e['x']),round(e['y'])) for e in missing() if e['n']=='roboport'),Counter((e['n'],e['x']//60*60,e['y']//60*60) for e in missing()).most_common(14)); print('lack',dict(lack),g.power(),flush=True); c_=g.stock().get('construction-robot',0); c_ and g.carry('construction-robot',min(25,c_),91,-15)
    st(); queue(); g.run(20); S=g.stock()
    g.say(k,'min',round((g.tick-t)/3600,1),'gone',sum(m.values()),g.queue(),{q:S.get(q,0) for q in('firearm-magazine','automation-science-pack','logistic-science-pack','iron-plate','inserter','small-electric-pole')},'silo',g.lua("rcon.print(#s.find_entities_filtered{name='rocket-silo',force=f}..' guns '..#s.find_entities_filtered{name='gun-turret',force=f})")); g.save('b88n'+str(k))
g.save('b88')
