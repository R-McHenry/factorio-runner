import base; from base import *; from bench import *; from repair import mend; from raid import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=wet(Shop(g,BENCH[:7]),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS); st()
labpacks(g,'military-science-pack',160); g.research('laser-turret')
for n in ('crossfeed','port_wet','tanks'): raise_stage(g,shop,n,w,st)
B={'steel-plate':1000,'processing-unit':200,'electric-engine-unit':200,'pipe':100,'concrete':1000}
more_robots(g,shop,60,st); g.save('b15')
shop.fetch({k:B[k] for k in ('steel-plate','processing-unit')})
shop.make({k:B[k] for k in ('electric-engine-unit','pipe','concrete')},idle=st,limit=7200)
g.say({k:g.stock().get(k,0) for k in B},'lost',losses(g))
x,y=BIG[0]; g.recipe(x+1,y+1,'rocket-silo'); ok=load(g,x-2,y+1,B,st); g.say('silo bill in',ok)
for _ in range(90):
    g.run(10); st()
    if not g.check(w.stages['silo'],real=True): break
g.say('silo',g.check(w.stages['silo'],real=True),g.queue(),g.stock().get('iron-plate')); g.save('b16')
