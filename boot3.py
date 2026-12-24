import base; from base import *; from bench import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for f in S2]; shop=Shop(g,BENCH[:7])
g.research('logistic-science-pack','steel-processing','military','gun-turret','stone-wall','logistics','radar')
for f,n in zip(S3,('halves','gc','sci1','labs1')):
    f(); raise_stage(g,shop,n,w); g.say(g.flow(['iron-plate','copper-plate','electronic-circuit','automation-science-pack','logistic-science-pack']),g.queue())
g.save('b4')
