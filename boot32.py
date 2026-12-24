import re; s=open('boot28.py').read(); exec(compile(s[:s.index("calm();")],'boot28','exec'))
s=open('boot27.py').read(); exec(s[s.index("def miss("):s.index("def quietly")])
from lasers import *; import lasers as Z
calm()
def north(r=1,sec=120):
    for _ in range(r):
        n=[e for e in miss() if e['y']<=-104]
        if not n: break
        have=N_.all(); c={i:v-have.get(i,0) for i,v in bill(n).items() if v>have.get(i,0)}
        a=g.stock(); k={i:v for i,v in c.items() if a.get(i,0)<v}
        if k: shop.make(k,limit=700,idle=st)
        if c: N_.send({i:min(v,g.stock().get(i,0)) for i,v in c.items()})
        calm(); g.build(n)
        for _ in range(sec//15): g.run(15); st()
        info('north still lacks',bill([e for e in miss() if e['y']<=-104]))
north(4); L=group(g,46,-214,2); order(g,L); N_.send({'small-electric-pole':20}); g.run(30); g.say('guard',Z.alive(g,L)); g.save('b32a')
g.say(g.flow(['copper-ore','copper-plate','iron-plate']))
shop.make({'laser-turret':40,'small-electric-pole':60},idle=st,limit=3000); info(g.stock().get('laser-turret')); g.save('b32')
