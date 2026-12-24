import base; from base import *; from bench import *; from repair import mend
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=wet(Shop(g,BENCH[:7]),WETP); shop.pull=PULL; st=Study(g,BLUE+PATH,('automation','logistic','chemical')); st()
raise_stage(g,shop,'fix1',w,st); raise_stage(g,shop,'bigs',w,st); ammo(g,shop,GUNS); mend(g,shop)
shop.make({'electric-engine-unit':230,'concrete':1000,'pipe':100},idle=st,limit=7200); g.say('bill',{k:g.stock().get(k,0) for k in ('electric-engine-unit','concrete','pipe','steel-plate','processing-unit','low-density-structure')})
ammo(g,shop,GUNS); g.say(g.flow(['processing-unit','low-density-structure','rocket-fuel','solid-fuel','plastic-bar','advanced-circuit','electronic-circuit','copper-plate','iron-plate','steel-plate']),'lost',losses(g),g.status())
g.save('b13')
