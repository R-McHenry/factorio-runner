LIB=True; exec(open('boot34.py').read())
from lasers import *; import lasers as Z
OCC={c for e in w.ents for c in w.tiles(e['n'],*e['t'],e['d'])}
st.st=Study(g,['space-platform-thruster','planet-discovery-vulcanus'],('automation','logistic','chemical','space')); st.st()
g.run(60); shop.make({'small-electric-pole':110},idle=st,limit=600); BOX=(20,-130,130,-60)
N_.send({'laser-turret':g.stock().get('laser-turret',0),'small-electric-pole':g.stock().get('small-electric-pole',0)}); N_.settle(30); info('ready'); g.save('b35e')
def more():
    shop.make({'laser-turret':24,'small-electric-pole':40},idle=st,limit=1800); N_.send({'laser-turret':24,'small-electric-pole':40})
sweep(g,BOX,foes,N_.stock,idle=st,k=8,skip=OCC,turns=2,make=more); sweep(g,BOX,foes,N_.stock,idle=st,k=5,skip=OCC,turns=4,make=more); info('foes',foes(g,BOX)); g.save('b36y')
