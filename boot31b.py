import re; s=open('boot28.py').read(); exec(compile(s[:s.index("calm();")],'boot28','exec'))
from lasers import *; import lasers as Z
B=(28,-180,76,-125); C={e for q in w.stages.values() for e in ()}
drawn_cells={c for e in w.ents if e['y']<-100 for c in w.tiles(e['n'],*e['t'],e['d'])}
def two(): st(); g.lua("for _,e in pairs(s.find_entities_filtered{type='item-request-proxy',area={{-60,-260},{120,-160}}}) do e.destroy() end")
def set_(x,y,k,sec=240):
    L=group(g,x,y,k,skip=drawn_cells); order(g,L); a=0; f0=foes(g,B)
    for i in range(sec//10):
        g.run(10); two() if i%6==5 else None; a=Z.alive(g,L); f=foes(g,B)
        if not f: break
        if a==4*k and i>8 and len(f)==len(f0): break
        f0=f
    g.say('lasers at',x,y,'poles',[p for p,_ in L][:14],'alive',a,'of',4*k,'foes',len(f)); return L
for (x,y,k) in ((40,-145,3),(47,-152,2),(50,-156,2),(56,-150,2)):
    F=foes(g,B)
    if not F: break
    t=min(F,key=lambda q:(q[1]-x)**2+(q[2]-y)**2)
    if k*4>N_.stock().get('laser-turret',0): k=N_.stock().get('laser-turret',0)//4
    if k: set_(x,y,k); info()
info(foes(g,B)); g.save('b31')
