import base; from base import *; from bench import *; from raid import *; from north import *
# the nests between the base and its copper: a hundred guns laid in at the northern depot, then blocks from there
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main'); drawn(); [f() for q in [S2,S3]+PRE for f in q]
shop=wet(Shop(g,BENCH2),WETP); shop.pull=PULL; st=Watch(g,Study(g,BLUE+PATH,('automation','logistic','chemical')),KEEPERS+BENCH[:7]); st.keep=[('repair-pack',20,60)]; N_=North(g,st); L0=losses(g)
def info(*a): g.say(*a,g.power(),g.robots(),'lost',losses(g)-L0,{k:g.stock().get(k,0) for k in('gun-turret','firearm-magazine','copper-plate','iron-plate')},'north',N_.all())
def calm(): g.lua("for _,e in pairs(s.find_entities_filtered{type={'entity-ghost'},area={{-60,-260},{120,-104}}}) do if e.ghost_name~='gun-turret' or true then e.destroy() end end")
calm(); g.lua("for _,e in pairs(s.find_entities_filtered{type='item-request-proxy',area={{-60,-260},{120,-110}}}) do e.destroy() end")
have=N_.all(); shop.make({'gun-turret':110-have.get('gun-turret',0),'firearm-magazine':1500},idle=st,limit=1800); info('made')
N_.send({'gun-turret':min(g.stock().get('gun-turret',0),110-have.get('gun-turret',0)),'firearm-magazine':min(1400,g.stock().get('firearm-magazine',0)-50)})
N_.settle(48); info('ready'); g.save('b28a')
B=(28,-180,76,-125)
raid(g,B,(28,-122),n=26,idle=st,turns=9,camp=True,keep=2,store=N_.stock,step=13)
info('raid over',foes(g,B)); g.save('b28')
