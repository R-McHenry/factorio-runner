# from b85n2: packs only, to finish inserter-capacity-bonus-1 before the raid from the west
# from b81a: the chests and poles for the new benches, then rounds, red and green packs from them
from fac import S as S_
LIB3=True; s_=open('boot81.py').read(); exec(s_[:s_.index("clear(); take()\nents")]); T0=g.tick
clear(); old=shop.p; n9=lambda n:int(g.lua(f"rcon.print(s.count_entities_filtered{{area={{{{31,30}},{{43,45}}}},name='{n}'}})"))
for x,y in NEW: w.put('assembling-machine-1',x,y); w.ins(x+1,y+3,S_); w.put('passive-provider-chest',x+1,y+4)
for y in (33,38,43):
    for x in (34,38): w.put('small-electric-pole',x,y)
DROP=near
new=Shop(g,NEW); new.pull=shop.pull; new.raws=shop.raws

for k in range(1,8):
    if g.done('inserter-capacity-bonus-1'): break
    S=g.stock()
    if k in(1,3): new.make({'automation-science-pack':63,'logistic-science-pack':63},limit=70)
    else: g.run(20)
    S=g.stock(); [labpacks(g,q,S[q]) for q in('automation-science-pack','logistic-science-pack') if S.get(q,0)>=8]
    st(); queue(); g.run(25)
    g.say(k,g.queue(),g.power(),'done',g.done('inserter-capacity-bonus-1'),g.lua("rcon.print(#s.find_entities_filtered{name='rocket-silo',force=f}..' guns '..#s.find_entities_filtered{name='gun-turret',force=f}..' reactor '..#s.find_entities_filtered{name='nuclear-reactor',force=f}..' labs '..#s.find_entities_filtered{name='lab',force=f})")); g.save('b87n'+str(k))
