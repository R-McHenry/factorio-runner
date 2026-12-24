import base; from base import *; from bench import *; from raid import *
g=Game(ROOT+'/.game/main'); drawn(); [f() for q in [S2,S3]+PRE for f in q]
shop=wet(Shop(g,BENCH2),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS+BENCH[:7]); st()
L0=losses(g); B=(50,96,125,165)
shop.make({'gun-turret':70,'firearm-magazine':1500},idle=st,limit=900)
g.say({k:v for k,v in g.stock().items() if k in('gun-turret','firearm-magazine','piercing-rounds-magazine','repair-pack','iron-plate','iron-gear-wheel')},g.robots(),'lost',losses(g)-L0)
for i in range(3):
    raid(g,B,(88,88) if i==0 else (92,92),idle=st,shop=shop,n=28,stock=60,turns=5); g.say('lost',losses(g)-L0,foes(g,B),g.ghosts()); g.save('b23'+'abc'[i])
    if not foes(g,B): break
