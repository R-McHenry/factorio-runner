import base; from base import *; from bench import *; from raid import *
# copper is out at home: north, port by port, through one group of nests
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main'); drawn(); [f() for q in [S2,S3]+PRE for f in q]
shop=wet(Shop(g,BENCH2),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS+BENCH[:7])
st.keep=[('firearm-magazine',50,900)]; L0=losses(g)
def nogh(): g.lua("for _,e in pairs(s.find_entities_filtered{ghost_name='gun-turret',area={{-100,-60},{400,200}}}) do e.destroy() end"); st()
from north import *
N_=North(g,st)
def need(names):
    k=set(q for q in g.check([e for n in names for e in w.stages[n]],real=True)); es=[e for n in names for e in w.stages[n] if f"{e['n']}@{e['x']},{e['y']}" in k]; return es
def up(names,wait=1500):
    """what these stages lack north of the gate is made, passed over, and built by the north's own robots"""
    t=0
    while t<wait:
        es=need(names); 
        if not es: g.say(names,'stand'); return True
        c=Counter(bill([e for e in es if e['y']<-104])); have=N_.all(); c={k:v-have.get(k,0) for k,v in c.items() if v>have.get(k,0)}
        a=g.stock(); m={k:v for k,v in c.items() if a.get(k,0)<v and k!='gun-turret'}
        if m: g.say('to make',m); shop.make(m,idle=nogh,limit=900)
        N_.send({k:min(v,g.stock().get(k,0)) for k,v in c.items()}); fresh(); g.build(es)
        for _ in range(8): g.run(15); t+=15; nogh()
    g.say(names,'wait on',bill(need(names)),N_.all()); return False

def fresh(): g.lua("for _,e in pairs(s.find_entities_filtered{type='entity-ghost',area={{-60,-260},{120,-55}}}) do e.destroy() end")
fresh(); raise_stage(g,shop,'north2',w,nogh,wait=300); g.run(60); g.say(g.robots())
N_.settle(30); g.say(g.robots()); up(['cu_home'],600); g.save('b25a'); up(['guns7'],240); up(['cu_mine'],240)
g.run(300); nogh(); g.say(g.flow(['copper-ore','copper-plate','iron-plate','electronic-circuit']),'lost',losses(g)-L0,g.ghosts(),g.robots(),N_.all()); g.save('b25')
