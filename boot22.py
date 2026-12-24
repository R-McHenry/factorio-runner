import base; from base import *; from bench import *; from raid import *
# the southern nests: they kill eight guns a minute
g=Game(ROOT+'/.game/main'); drawn(); [f() for q in [S2,S3]+PRE for f in q]
shop=wet(Shop(g,BENCH2),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS+BENCH[:7]); st()
L0=losses(g); B=(50,96,125,165); g.say(len(foes(g,B)),{k:v for k,v in g.stock().items() if k in('gun-turret','firearm-magazine','piercing-rounds-magazine','repair-pack','iron-plate','iron-gear-wheel','processing-unit','low-density-structure','rocket-fuel')},g.robots())
raid(g,B,(92,98),idle=st,shop=shop,n=28,stock=60,turns=14)
g.say('raid over','lost',losses(g)-L0,foes(g,B)); g.save('b23')
