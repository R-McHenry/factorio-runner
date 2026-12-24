import base; from base import *; from bench import *; from repair import mend; from raid import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=wet(Shop(g,BENCH[:7]),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS); st()
g.say(g.queue(),g.robots())
START=tuple(map(int,sys.argv[2].split(","))) if len(sys.argv)>2 else (268,-2)
D=[(242,-16),(243,-16),(244,-16),(245,-16)]
g.lua("for _,e in pairs(s.find_entities_filtered{area={{255,-40},{320,10}},ghost_name='gun-turret',force=f}) do e.destroy() end")
raid(g,(235,-90,320,0),START,idle=st,shop=shop,n=24,stock=30,depot=D)
g.say('raid over','lost',losses(g)); g.save('b18')
