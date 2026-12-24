LIB=True; exec(open('boot34.py').read())
from lasers import *; import lasers as Z
OCC={c for e in w.ents for c in w.tiles(e['n'],*e['t'],e['d'])}
st.st=Study(g,['planet-discovery-vulcanus','planet-discovery-fulgora','planet-discovery-gleba'],('automation','logistic','chemical','space')); st.st()
def back(x0,y0,x1,y1): 
    n=0
    for l in g.lua(f"for _,e in pairs(s.find_entities_filtered{{name='laser-turret',force=f,area={{{{{x0},{y0}}},{{{x1},{y1}}}}}}}) do e.order_deconstruction(f) rcon.print('x') end").split(): n+=1
    return n
def guard(places):
    for x,y,k in places:
        k=min(k,g.stock().get('laser-turret',0)//4)
        if not k: g.say('no lasers for',x,y); continue
        L=group(g,x,y,k,skip=OCC); order(g,L)
        for _ in range(12):
            g.run(10)
            if Z.alive(g,L)==4*k: break
        g.say('guard',x,y,Z.alive(g,L),'of',4*k)
if not globals().get('LIB2'):
    g.say('lasers called back',back(43,-127,84,-101)); g.run(60); st()
    shop.make({'small-electric-pole':90},idle=st,limit=600)
    raise_stage(g,shop,'steam',w,st,wait=600); g.run(60); info('steam',g.status((-4,-70,16,-40))); g.save('b37a')
    guard([(24,-196,1)]); patch(); guard([(6,-211,2),(24,-227,2),(22,-176,1)]); patch(); g.save('b37b')
    if g.stock().get('laser-turret',0)<20: shop.make({'laser-turret':24,'small-electric-pole':40},idle=st,limit=1500)
    B=(70,-270,105,-235); sweep(g,B,foes,g.stock,idle=st,k=6,skip=OCC,turns=4); info(foes(g,B)); g.save('b37')
