import base; from base import *; from bench import *; from raid import *
# the south was breached: poles first, then all that is missing
g=Game(ROOT+'/.game/main'); drawn(); [f() for q in [S2,S3]+PRE for f in q]
shop=wet(Shop(g,BENCH2),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS+BENCH[:7]); keep=st.keep; st.keep=[]; L0=losses(g)
KIT=8.5,8.5
g.lua("local e=s.find_entity('roboport',{8,8}) local r={} local i=e.get_inventory(defines.inventory.roboport_robot) for k=1,#i do if i[k].valid_for_read and i[k].name=='logistic-robot' then r[#r+1]={inventory=defines.inventory.roboport_robot,stack=k-1,count=i[k].count} end end if #r>0 then s.create_entity{name='item-request-proxy',position=e.position,force=f,target=e,modules={},removal_plan={{id={name='logistic-robot'},items={in_inventory=r}}}} end")
def up():
    m=g.check(w.ents,real=True); m=set(q for q in m if not(q.startswith('transport-belt') and q.endswith(',25.5')))
    return [e for e in w.ents if f"{e['n']}@{e['x']},{e['y']}" in m]
for r in range(6):
    es=up(); c=Counter(SIZE[e['n']][3] for e in es); g.say('missing',dict(c))
    if not es: break
    g.build(es); a=g.stock()
    P={k:v+20 for k,v in c.items() if k.endswith('pole') and a.get(k,0)<v}
    if P: shop.make(P,idle=st,limit=600); g.run(60)
    a=g.stock(); R={k:v-a.get(k,0) for k,v in c.items() if a.get(k,0)<v and not k.endswith('pole')}
    if R: shop.make(R,idle=st,limit=900)
    g.run(60); st()
st.keep=keep; g.say(g.robots(),'lost',losses(g)-L0,g.ghosts()); g.save('b22c')
