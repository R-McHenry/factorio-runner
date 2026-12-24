import base; from base import *; from bench import *; from repair import mend; from raid import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=wet(Shop(g,BENCH[:7]),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS); st.keep=[('firearm-magazine',50,300),('iron-gear-wheel',50,50),('gun-turret',5,4)]
# plates for the first splitters: the idle end of the second iron lane is lifted with what lies on it
g.decon(100,25,195,25,['transport-belt'])
g.lua("for _,e in pairs(s.find_entities_filtered{area={{250,-40},{290,-14}},name='gun-turret',force=f}) do e.order_deconstruction(f) end")
g.run(90); g.say(g.stock().get('iron-plate'),g.stock().get('gun-turret'))
mine_=[e for n in ('coal2','mine_ne','ore_home','dark1') for e in w.stages[n]]+[e for e in w.stages['coal2']]
raise_stage(g,shop,'coal2',w,st,wait=200); g.build(w.stages['guns5']); raise_stage(g,shop,'mine_ne',w,st,wait=200); raise_stage(g,shop,'ore_home',w,st,wait=200)
raise_stage(g,shop,'dark1',w,st,wait=200); raise_stage(g,shop,'guns5',w,st,wait=300)
g.say('field',g.status((250,-80,310,-20)),'lost',losses(g),g.flow(['iron-ore','iron-plate','coal'])); g.save('b19')
