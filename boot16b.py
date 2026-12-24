import base; from base import *; from bench import *; from raid import *
g=Game(ROOT+'/.game/main'); st=Watch(g,Study(g,[]),KEEPERS); 
for i in range(30):
    a=g.stock()
    if a.get('gun-turret',0)>=24 and a.get('firearm-magazine',0)>=290: break
    g.run(10)
g.say(a.get('gun-turret'),a.get('firearm-magazine'),g.robots())
raid(g,(235,-90,320,0),(268,-20),n=24,idle=st,turns=6)
g.say('raid over','lost',losses(g),foes(g,(235,-90,320,0))); g.save('b18')
