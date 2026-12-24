import base; from base import *; from bench import *; from repair import mend; from raid import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=wet(Shop(g,BENCH[:7]),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS); st()
raise_stage(g,shop,'depot',w,st) if g.check(w.stages['depot'],real=True) else 0
raise_stage(g,shop,'port_wet',w,st)
more_robots(g,shop,60,st)
g.say('lost',losses(g)); g.save('b15r')
