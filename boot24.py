import base; from base import *; from bench import *; from raid import *
# copper is out at home: north, port by port, through one group of nests
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main'); drawn(); [f() for q in [S2,S3]+PRE for f in q]
shop=wet(Shop(g,BENCH2),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS+BENCH[:7])
st.keep=[('firearm-magazine',50,500),('iron-gear-wheel',50,200),('gun-turret',5,20),('repair-pack',20,60)]
st.keep=[('firearm-magazine',50,900)]
L0=losses(g); st()
LENT=[(-23,-36),(-13,-39),(35,-43),(59,-39),(147,43),(171,43),(195,37),(195,-21),(155,-39),(179,-39),(-45,13),(-43,51)]
def nogh(): g.lua("for _,e in pairs(s.find_entities_filtered{ghost_name='gun-turret',area={{-100,-60},{400,200}}}) do e.destroy() end"); st()
nogh()
if '--lent' not in sys.argv:
    for x,y in LENT:
        for i in (0,2):
            for j in (0,2): g.lua(f"local e=s.find_entity('gun-turret',{{{x+i},{y+j}}}) if e then e.order_deconstruction(f) end")
    for _ in range(30):
        g.run(10); nogh()
        if g.stock().get('gun-turret',0)>=46 and g.stock().get('firearm-magazine',0)>700: break
    g.say('guns lent',g.stock().get('gun-turret'),g.stock().get('firearm-magazine'))
# no raid: corridor and field lie over 30 cells from the nests, out of the worms' reach; the lent guns guard them
from north import *
N_=North(g,st)
old=g.lua("local e=s.find_entity('roboport',{14,-127}) if e then e.order_deconstruction(f) rcon.print('old port goes') end"); g.run(60)
raise_stage(g,shop,'north2',w,nogh,wait=400); g.say(old,g.robots())
N_.settle(45); g.save('b24n'); g.say('north',N_.stock(),g.robots())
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
        N_.send({k:min(v,g.stock().get(k,0)) for k,v in c.items()}); g.build(es)
        for _ in range(8): g.run(15); t+=15; nogh()
    g.say(names,'wait on',bill(need(names)),N_.all()); return False
N_.send({'firearm-magazine':600})
up(['north3']); up(['guns7'],900); g.save('b24c'); up(['cu_mine']); up(['cu_home']); g.save('b24d')
g.run(300); nogh(); g.say(g.flow(['copper-ore','copper-plate','iron-plate','electronic-circuit']),'lost',losses(g)-L0,g.ghosts(),g.robots(),N_.all()); g.save('b24')
