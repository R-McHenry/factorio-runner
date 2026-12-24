import base; from base import *; from bench import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for f in S2]; [f() for f in S3]; shop=Shop(g,BENCH[:7])
from repair import mend
mend(g,shop); g.run(600)
g.research('logistic-science-pack','steel-processing','military','gun-turret','stone-wall','logistics','radar')
g.run(300); g.research('automation-2','electric-energy-distribution-1','engine','advanced-material-processing','fluid-handling','oil-gathering','military-2')
S4[0](); raise_stage(g,shop,'iron2',w); g.run(120); g.say(g.flow(['iron-plate','copper-plate','electronic-circuit','automation-science-pack','logistic-science-pack']),g.queue())
g.save('b5')
