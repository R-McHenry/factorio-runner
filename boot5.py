import base; from base import *; from bench import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for f in S2+S3+S4]; shop=Shop(g,BENCH[:7]); shop.pull=PULL; st=Study(g,PATH)
S5[0](); raise_stage(g,shop,'port6',w,st); raise_stage(g,shop,'bricks',w,st)
for k in KILNS: g.carry('coal',50,*k)
S5[1](); raise_stage(g,shop,'steel',w,st)
g.run(300); st(); g.say(g.flow(['iron-plate','copper-plate','electronic-circuit','steel-plate','stone-brick','automation-science-pack','logistic-science-pack']),g.queue()); g.save('b6')
