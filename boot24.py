import base; from base import *; from bench import *; from raid import *
# copper is out at home: north, port by port, through one group of nests
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main'); drawn(); [f() for q in [S2,S3]+PRE for f in q]
shop=wet(Shop(g,BENCH2),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS+BENCH[:7])
st.keep=[('firearm-magazine',50,500),('iron-gear-wheel',50,200),('gun-turret',5,20),('repair-pack',20,60)]
L0=losses(g); D={(int(e['x']),int(e['y'])) for e in w.ents if e['n']=='gun-turret'}
n=0
for l in g.lua("for _,e in pairs(s.find_entities_filtered{name='gun-turret',force=f,area={{50,97},{125,170}}}) do rcon.print(e.position.x..' '..e.position.y) end").split('\n'):
    if l.strip():
        x,y=map(float,l.split())
        if (int(x),int(y)) not in D: g.lua(f"local e=s.find_entity('gun-turret',{{{x},{y}}}) e.order_deconstruction(f)"); n+=1
g.say('guns called back',n); g.run(60); st()
for q in ('north1','north2'): raise_stage(g,shop,q,w,st,wait=400)
g.save('b24a')
B=(28,-180,76,-125); raid(g,B,(27,-126),n=20,idle=st,shop=shop,stock=40,turns=12)
g.say('north raid over','lost',losses(g)-L0,foes(g,B),g.robots(),{k:g.stock().get(k,0) for k in('gun-turret','firearm-magazine','copper-plate')}); g.save('b24b')
for q in ('north3','north4'): raise_stage(g,shop,q,w,st,wait=400)
g.save('b24c')
raise_stage(g,shop,'cu_mine',w,st,wait=900); raise_stage(g,shop,'cu_home',w,st,wait=900)
g.save('b24d'); raise_stage(g,shop,'guns7',w,st,wait=600)
g.run(300); st(); g.say(g.flow(['copper-ore','copper-plate','iron-plate','electronic-circuit']),'lost',losses(g)-L0,g.ghosts(),g.robots()); g.save('b24')
