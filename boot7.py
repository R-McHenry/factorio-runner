import base; from base import *; from bench import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for f in S2+S3+S4+S5+S6]; shop=Shop(g,BENCH[:7]); shop.pull=PULL; st=Study(g,PATH)
g.lua("f.research_queue={}")
S7[0](); raise_stage(g,shop,'port_moved',w,st)
S7[1](); raise_stage(g,shop,'redcirc',w,st)
S7[2](); raise_stage(g,shop,'blue',w,st)
g.run(300); st(); g.say(g.flow(['iron-plate','copper-plate','electronic-circuit','steel-plate','plastic-bar','sulfur','advanced-circuit','engine-unit','chemical-science-pack','automation-science-pack','logistic-science-pack']),g.queue()); g.save('b8')
