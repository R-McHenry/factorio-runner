import base; from base import *; from bench import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); shop=Shop(g,BENCH[:3])
last=[g.tick]
def tend():
    if g.tick-last[0]>3*3600:
        last[0]=g.tick
        for a,b in PIT: g.carry('coal',6,*a); g.carry('coal',4,*b)
        for c in ((38,52),(41,51)): g.carry('coal',6,*c)
g.decon(14,-9,45,-6,['stone-furnace'])
S2[0](); raise_stage(g,shop,'bench3',w,tend); shop=Shop(g,BENCH[:7])
S2[1](); 
raise_stage(g,shop,'coal1',w,tend); raise_stage(g,shop,'iron1',w,tend)
g.say(g.queue(),g.flow(['iron-plate','copper-plate','coal'])); g.save('b2')
S2[2](); raise_stage(g,shop,'fe_out',w,tend)
S2[3](); raise_stage(g,shop,'cu1',w,tend)
g.run(120); g.say(g.flow(['iron-plate','copper-plate','coal','iron-ore']),g.stock()); g.save('b3')
