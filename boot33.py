import re; s=open('boot28.py').read(); exec(compile(s[:s.index("calm();")],'boot28','exec'))
s=open('boot27.py').read(); exec(s[s.index("def miss("):s.index("def quietly")])
from lasers import *; import lasers as Z
OCC={c for e in w.ents for c in w.tiles(e['n'],*e['t'],e['d'])}
B=(50,100,125,165); info(foes(g,B))
sweep(g,B,foes,g.stock,idle=st,k=4,skip=OCC,turns=16); info('foes',foes(g,B)); g.save('b33')
