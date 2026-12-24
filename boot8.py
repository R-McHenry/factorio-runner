import base; from base import *; from bench import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for f in S2+S3+S4+S5+S6+S7]; shop=Shop(g,BENCH[:7]); shop.pull=PULL; st=Study(g,BLUE+PATH,('automation','logistic','chemical'))
st(); 
for k in KILNS: g.carry('coal',50,*k)
S8[0](); raise_stage(g,shop,'guns1',w,st); ammo(g,shop,GUNS); g.say('north armed')
S8[1](); raise_stage(g,shop,'guns2',w,st); ammo(g,shop,GUNS); g.run(60); ammo(g,shop,GUNS); g.say('ring armed','lost',losses(g))
S8[2](); raise_stage(g,shop,'copper2',w,st)
g.run(300); st(); g.say(g.flow(['iron-plate','copper-plate','electronic-circuit','steel-plate','plastic-bar','sulfur','advanced-circuit','engine-unit','chemical-science-pack','automation-science-pack','logistic-science-pack']),g.queue(),'lost',losses(g))
g.save('b9')
