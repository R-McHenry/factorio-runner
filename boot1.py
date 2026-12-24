import base; from base import *; from bench import *
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
drawn(); shop=Shop(g,BENCH[:3])
g.build(w.stages['ports']); g.wait(120); g.run(30); g.say('ports',g.robots())
g.build(w.stages['burners']); g.build(w.stages['kilns']); g.wait(200); 
for a,b in PIT: g.carry('coal',5,*a); g.carry('coal',4,*b)
for c in ((38,52),(41,51)): g.carry('coal',5,*c)
for i,(x,y) in enumerate(KILN): g.carry('iron-ore' if i<4 else 'copper-ore',50,x,y); g.carry('coal',5,x,y)
g.say('burning'); T0=g.tick
last=[g.tick,0]
def tend():
    """fuel for the pits every three minutes, ore for the kilns"""
    if g.tick-last[0]>3*3600:
        last[0]=g.tick; last[1]+=1
        for a,b in PIT: g.carry('coal',6,*a); g.carry('coal',4,*b)
        for c in ((38,52),(41,51)): g.carry('coal',6,*c)
        for i,(x,y) in enumerate(KILN):
            o,p=('iron-ore','iron-plate') if i<4 else ('copper-ore','copper-plate')
            if last[1]<=3: g.carry(p,50,x,y,'out')
            if last[1]==1: g.carry(o,50,x,y); g.carry('coal',4,x,y)
shop.make({'electronic-circuit':12,'iron-gear-wheel':10},idle=tend); g.say('parts')
shop.make({'lab':1,'automation-science-pack':10},idle=tend); g.say('lab and packs',{k:g.stock().get(k) for k in('iron-plate','copper-plate','coal','stone')})
g.build(w.stages['labs0'][:1]+[e for e in w.stages['labs0'] if 'pole' in e['n']]); g.wait(60)
g.research('automation','electric-mining-drill','logistics'); g.carry('automation-science-pack',10,*LABS0[0])
shop.make({'automation-science-pack':45},idle=tend); g.carry('automation-science-pack',45,*LABS0[0]); g.say('packs',g.queue(),{k:g.stock().get(k) for k in('iron-plate','copper-plate','coal','stone')})
while not g.done('automation'): g.run(5); tend()
g.say('automation',g.flow(['iron-plate','copper-plate','coal'])); g.save('b1')
