import base; from base import *; from bench import *; from repair import mend
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=wet(Shop(g,BENCH[:7]),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),GUNS); st()
g.lua("for _,e in pairs(s.find_entities_filtered{type='entity-ghost',force=f}) do if e.position.y<0 and e.position.x>240 then end end")
raise_stage(g,shop,'fix1',w,st); raise_stage(g,shop,'magmill',w,st); raise_stage(g,shop,'bigs',w,st)
raise_stage(g,shop,'guns4',w,st); g.say('west stands','lost',losses(g)); raise_stage(g,shop,'batteries',w,st)
mend(g,shop); shop.make(SPARES,idle=st); g.say(g.robots(),g.ghosts(),'lost',losses(g)); g.save('b13')
