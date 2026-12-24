import base; from base import *; from bench import *; from repair import mend; from raid import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; old=wet(Shop(g,BENCH[:7]),WETP); old.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS); st.keep=st.KEEP[:3]; st()
L0=losses(g)
raise_stage(g,old,'shop2',w,st,wait=200) if g.check(w.stages['shop2'],real=True) else 0; g.say('second workshop','lost',losses(g)-L0)
shop=wet(Shop(g,BENCH2),WETP); shop.pull=PULL; st.p=KEEPERS+BENCH[:7]; st.keep=st.KEEP; st(); g.save('b22a')
raise_stage(g,shop,'port_south',w,st,wait=100)
shop.make({'gun-turret':50,'repair-pack':100},idle=st); more_robots(g,shop,100,st); g.say('lost',losses(g)-L0); g.save('b22')
