import base; from base import *; from bench import *; from repair import mend; from raid import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=wet(Shop(g,BENCH[:7]),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS); st()
raise_stage(g,shop,'port_south',w,st,wait=200); L0=losses(g)
shop.make({'gun-turret':60,'firearm-magazine':1000},idle=st,limit=3600); g.say('ready',g.robots())
raid(g,(65,108,118,158),(92,100),idle=st,shop=shop,n=28,stock=60,turns=14)
g.say('raid over','lost',losses(g)-L0,foes(g,(65,108,118,158)))
g.lua("for _,e in pairs(s.find_entities_filtered{area={{65,97},{118,158}},name='gun-turret',force=f}) do e.order_deconstruction(f) end")
g.save('b22')
