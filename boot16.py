import base; from base import *; from bench import *; from repair import mend; from raid import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=wet(Shop(g,BENCH[:7]),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS); st()
g.say(g.queue(),g.robots())
raise_stage(g,shop,'depot',w,st); raise_stage(g,shop,'port_ne',w,st)
shop.make({'gun-turret':60,'firearm-magazine':1500},idle=st,limit=5400)
D=[(242,-16),(243,-16),(244,-16),(245,-16)]
front(g,D,50,1000,st); g.say('front stocked',g.robots()); g.save('b17')
raid(g,(235,-90,320,0),(268,-2),idle=st,shop=shop)
g.say('raid over','lost',losses(g)); g.save('b18')
