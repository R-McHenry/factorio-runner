import base; from base import *; from bench import *; from repair import mend; from raid import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=wet(Shop(g,BENCH[:7]),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS); st()
g.save('b19'); L0=losses(g)
shop.make({'repair-pack':200,'gun-turret':30},idle=st); g.say('repair packs in','lost',losses(g)-L0)
raise_stage(g,shop,'plant2',w,st,wait=200)
raise_stage(g,shop,'guns6',w,st,wait=300); g.run(120); st(); g.say('lost',losses(g)-L0,g.ghosts()); g.save('b19b')
