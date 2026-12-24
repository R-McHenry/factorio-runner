import base; from base import *; from bench import *; from repair import mend; from raid import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=wet(Shop(g,BENCH[:7]),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS); st()
labpacks(g,'military-science-pack',160)
raise_stage(g,shop,'crossfeed',w,st)
raise_stage(g,shop,'port_ne',w,st); g.say(g.robots())
shop.make({'gun-turret':45,'firearm-magazine':700},idle=st,limit=5400)
raid(g,(235,-90,320,0),(268,-2),idle=st,shop=shop)
g.say('raid over','lost',losses(g)); g.save('b15')
