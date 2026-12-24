import base; from base import *; from bench import *; from repair import mend; from raid import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=wet(Shop(g,BENCH[:7]),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS); st.keep=[('firearm-magazine',50,300),('iron-gear-wheel',50,50),('gun-turret',5,4)]
raise_stage(g,shop,'port_mine',w,st,wait=150); raise_stage(g,shop,'ports_far',w,st,wait=200); mend(g,shop)
raise_stage(g,shop,'plant2',w,st,wait=200); raise_stage(g,shop,'guns5',w,st,wait=300)
g.say('field',g.status((250,-80,310,-20)),'lost',losses(g),g.flow(['iron-ore','iron-plate','coal'])); g.save('b19')
