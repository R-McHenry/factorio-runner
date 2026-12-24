import base; from base import *; from bench import *; from raid import *; from north import *
# copper is back: guns home, robots, then the pad for white science
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main'); drawn(); [f() for q in [S2,S3]+PRE for f in q]
shop=wet(Shop(g,BENCH2),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS+BENCH[:7]); N_=North(g,st); L0=losses(g)
def info(*a): g.say(*a,g.robots(),'lost',losses(g)-L0,{k:g.stock().get(k,0) for k in('gun-turret','firearm-magazine','copper-plate','iron-plate','steel-plate','processing-unit','low-density-structure','space-platform-foundation')})
def miss(*skip):
    k=set(q for q in g.check([e for e in w.ents if not(e['n']=='transport-belt' and e['y']==25.5)],real=True)); return [e for e in w.ents if f"{e['n']}@{e['x']},{e['y']}" in k]
def quietly(): pass
def north(r=1):
    for _ in range(r):
        n=[e for e in miss() if e['y']<=-104]; have=N_.all(); c={i:v-have.get(i,0) for i,v in bill(n).items() if v>have.get(i,0)}
        if have.get('firearm-magazine',0)<300: c['firearm-magazine']=400-have.get('firearm-magazine',0)
        a=g.stock(); k={i:v for i,v in c.items() if a.get(i,0)<v}
        if k: shop.make(k,limit=700)
        if c: N_.send({i:min(v,g.stock().get(i,0)) for i,v in c.items()})
        g.lua("for _,e in pairs(s.find_entities_filtered{type='entity-ghost',force=f,area={{-60,-260},{120,-104}}}) do e.destroy() end"); g.build(n); st.rounds(); g.run(60); st.rounds()
        info('north still lacks',bill([e for e in miss() if e['y']<=-104]),N_.all())
N_.st=None; g.lua("for _,e in pairs(s.find_entities_filtered{ghost_name='gun-turret',force=f}) do e.destroy() end")
north(3); g.save('b27n')
N_.st=st
for r in range(4):
    north()
    st(); m=miss(); s=[e for e in m if e['y']>-104]; n=[e for e in m if e['y']<=-104]
    info('south lacks',bill(s),'north lacks',bill(n))
    if not m: break
    a=g.stock(); k={i:c for i,c in bill(s).items() if a.get(i,0)<c}
    shop.make(k,idle=st,limit=600)
    g.lua("for _,e in pairs(s.find_entities_filtered{type='entity-ghost',force=f}) do if e.ghost_name~='spidertron' then e.destroy() end end"); g.build(m)
    for _ in range(10): g.run(15); st()
g.save('b27a'); more_robots(g,shop,60,st); info(g.flow(['copper-ore','copper-plate','iron-plate','electronic-circuit','automation-science-pack','chemical-science-pack'])); g.save('b27')
