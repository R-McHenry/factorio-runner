import base; from base import *; from bench import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); [f() for f in S2+S3+S4+S5]; shop=Shop(g,BENCH[:7]); shop.pull=PULL; st=Study(g,PATH)
S6[0](); raise_stage(g,shop,'wells',w,st,parts=[e for e in w.stages['oil'] if e['n'] in SUPPLY or e['n']=='pumpjack'])
while not g.done('oil-processing'): g.run(10)
g.say('crude'); st(); raise_stage(g,shop,'oil',w,st)
g.run(120); st(); g.say(g.queue(),g.status((0,-30,45,5)))
g.save('b7')
if len(sys.argv)>2: sys.exit()
