LIB=True; exec(open('boot34.py').read())
from lasers import *; import lasers as Z
OCC={c for e in w.ents for c in w.tiles(e['n'],*e['t'],e['d'])}
st.st=Study(g,['space-platform-thruster','planet-discovery-vulcanus'],('automation','logistic','chemical','space')); st.st()
BOX=(20,-130,130,-60); nog=lambda:g.lua("for _,e in pairs(s.find_entities_filtered{type='entity-ghost',force=f}) do e.destroy() end"); nog()
n=g.stock().get('repair-pack',0); n and load(g,46,-11,{'repair-pack':min(n,100)},None,200); g.say('packs hidden',n,g.stock().get('repair-pack'),g.robots())
while len(foes(g,BOX))>4 and sweep(g,BOX,foes,N_.stock,idle=None,k=8 if len(foes(g,BOX))>12 else 3,skip=OCC,turns=1) is not None and N_.stock().get('laser-turret',0)>=8: pass
info(foes(g,BOX)); g.save('b36w')
raise_stage(g,shop,'port_join',w,None,wait=900); g.run(60); info('joined'); g.save('b36x')
def more(): shop.make({'laser-turret':16,'small-electric-pole':40},idle=st,limit=1800)
raise_stage(g,shop,'port_mid',w,None,wait=600); shop.make({'small-electric-pole':40},limit=600)
sweep(g,BOX,foes,g.stock,k=5,skip=OCC,turns=6,make=more); info('foes',foes(g,BOX)); g.save('b36y')
more_robots(g,shop,80,st); info(); g.save('b36z')
