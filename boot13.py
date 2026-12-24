import base; from base import *; from bench import *; from repair import mend
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for q in [S2,S3]+PRE for f in q]; shop=wet(Shop(g,BENCH[:7]),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS); st()
shop.make({'firearm-magazine':600},idle=st); 
raise_stage(g,shop,'bench7',w,st); g.run(60); st(); g.run(60); st(); g.say('empty turrets',st.empty,'lost',losses(g))
g.say({k:g.stock().get(k,0) for k in ('steel-plate','stone-brick','processing-unit','advanced-circuit','coal','iron-plate','gun-turret','firearm-magazine')}, g.flow(['steel-plate','iron-plate','copper-plate','electronic-circuit','advanced-circuit','processing-unit','low-density-structure','plastic-bar','rocket-fuel','stone-brick','chemical-science-pack']))
for k in KILNS: g.carry('coal',50,*k)
shop.make({'military-science-pack':160},idle=st,limit=5400); g.say('military packs',g.stock().get('military-science-pack'),'lost',losses(g),'empty',st.empty)
g.save('b14')
