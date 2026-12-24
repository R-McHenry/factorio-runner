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
L1=set_(31,-135,5); info(); g.save('b31a')
if Z.alive(g,L1)>=10:
    L2=set_(41,-145,3); info()
    if foes(g,B): L3=set_(48,-152,2)
info(foes(g,B)); g.save('b31b')
