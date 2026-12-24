import base; from base import *; from bench import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE[:-1] for f in q]; shop=Shop(g,BENCH[:7]); shop.pull=PULL; st=Study(g,BLUE+PATH,('automation','logistic','chemical'))
g.lua("for _,e in pairs(s.find_entities_filtered{ghost_name='gun-turret',area={{197,3},{204,10}}}) do e.destroy() end s.find_entity('iron-chest',{157.5,13.5}).get_inventory(1).set_bar(3)")
S9[1](); raise_stage(g,shop,'taps2',w,st)
S9[0](); raise_stage(g,shop,'ports9',w,st); g.run(60); g.say(g.robots(),g.check(w.ents,real=True)); 
from repair import mend
ammo(g,shop,GUNS); g.run(120); ammo(g,shop,GUNS); st(); g.say('ammo',g.check(w.ents,real=True)[:9],g.queue(),'lost',losses(g))
g.save('b10')
