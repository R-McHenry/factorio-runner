import base; from base import *; from bench import *; from repair import mend; from raid import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=wet(Shop(g,BENCH[:7]),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS); st.keep=[('firearm-magazine',50,300),('iron-gear-wheel',50,50),('gun-turret',5,4)]
# the raid's guns come home but for the last block
g.lua("for _,e in pairs(s.find_entities_filtered{area={{250,-40},{290,-14}},name='gun-turret',force=f}) do e.order_deconstruction(f) end")
g.decon(100,25,195,25,['transport-belt']); g.run(60); raise_stage(g,shop,'coal2',w,st); raise_stage(g,shop,'mine_ne',w,st); raise_stage(g,shop,'ore_home',w,st); raise_stage(g,shop,'guns5',w,st)
g.say('field',g.status((250,-80,310,-20)),'lost',losses(g)); g.save('b19')
