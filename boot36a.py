LIB=True; exec(open('boot34.py').read())
from lasers import *; import lasers as Z
OCC={c for e in w.ents for c in w.tiles(e['n'],*e['t'],e['d'])}
st.st=Study(g,['space-platform-thruster','planet-discovery-vulcanus'],('automation','logistic','chemical','space')); st.st()
def more(): shop.make({'laser-turret':24,'small-electric-pole':50},idle=st,limit=1800)
take(g,[((0,0),[(float(a),float(b)) for a,b in (q.split(',') for q in g.lua("for _,e in pairs(s.find_entities_filtered{name='laser-turret',force=f,area={{60,113},{130,170}}}) do rcon.print(e.position.x..','..e.position.y) end").split()) ])]); g.run(60); st()
shop.make({'small-electric-pole':80},idle=st,limit=600)
if g.stock().get('laser-turret',0)<24: more()
info('lasers',g.stock().get('laser-turret'))
for B in ((20,-130,130,-60),): sweep(g,B,foes,g.stock,idle=st,k=5,skip=OCC,turns=12,make=more); info('foes',foes(g,B))
g.save('b36z')
