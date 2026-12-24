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
B=(28,-180,76,-125); raid(g,B,(27,-126),n=23,idle=nogh,turns=14,camp=False,keep=1)
g.say('north raid over','lost',losses(g)-L0,foes(g,B),g.robots(),{k:g.stock().get(k,0) for k in('gun-turret','firearm-magazine','copper-plate')}); g.save('b24b')
if len(foes(g,B))>4: sys.exit('the nests stand')
for q in ('north3','north4'): raise_stage(g,shop,q,w,st,wait=400)
g.save('b24c')
raise_stage(g,shop,'cu_mine',w,st,wait=900); raise_stage(g,shop,'cu_home',w,st,wait=900)
g.save('b24d'); raise_stage(g,shop,'guns7',w,st,wait=600)
g.run(300); st(); g.say(g.flow(['copper-ore','copper-plate','iron-plate','electronic-circuit']),'lost',losses(g)-L0,g.ghosts(),g.robots()); g.save('b24')
