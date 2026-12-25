# from b47, the whole last hour again with what was learned: the wide wings' ghosts off, fast hand for the round maker, the northern field's lasers on the base's north side, then all as in b49
SV='b56'; LIB5=True; exec(open('boot49.py').read()); exec(open('posts.py').read()); SWAP=False
DROP=lambda e:(e['y']<-104 and e['n']!='small-electric-pole') or (e['y']<-30 and e['x']>262 and e['n']!='gun-turret')      # the far fields took every robot for their belts; 14,000 iron and 6,000 copper lie in store
EXTRA={'iron-plate':2300}; auto=Auto(); st.st=Study(g,['planet-discovery-gleba','planet-discovery-fulgora'],('automation','logistic','chemical','space')); st()
P_=';'.join(f'{x},{y}' for x,y in W.floor)
g.say(o.lua(f"local w={{}} for q in ('{P_};'):gmatch('([^;]+);') do w[q]=true end local n=0 for _,e in pairs(s.find_entities_filtered{{type='tile-ghost'}}) do if not w[math.floor(e.position.x)..','..math.floor(e.position.y)] then e.destroy() n=n+1 end end rcon.print(n..' ghosts off')")); o.tiles(W); o.build(W); o.wire(W)
g.say('moved',back(-30,-232,48,-210)+back(136,97,160,110)); labpacks(g,'space-science-pack',800); shop.fetch({'processing-unit':700,'low-density-structure':700,'steel-plate':1500})
def aboard(): return {k:v for k,v in o.hold().items() if k in('firearm-magazine','iron-plate','iron-ore')}
def lay(places):
    '''lasers ordered, not waited for'''
    for x,y,k_ in places:
        if g.stock().get('laser-turret',0)<4: return
        if int(g.lua(f"rcon.print(#s.find_entities_filtered{{name='laser-turret',force=f,position={{{x},{y}}},radius=5}})"))>=3: continue
        L=group(g,x,y,1,skip=OCC); order(g,L); g.say('laid',x,y,len(L))
HOT=[(92,-34,1),(100,-38,1),(112,-36,1),(-14,-62,1),(124,-38,1),(84,-38,1),(150,72,1),(140,-38,1),(222,-22,1),(-8,-76,1),(168,-40,1),(244,8,1),(190,-40,1),(-66,30,1),(110,86,1),(252,42,1)]
for i_ in range(2): g.carry('advanced-circuit',200,157,13,'out')      # the works' own buffer: spare ports, for one port at (92,-14) carries the whole network
fix(); g.run(45); info('lasers',g.stock().get('laser-turret'),'adv',g.stock().get('advanced-circuit')); lay(HOT); shop.make({'small-electric-pole':60,'roboport':3,'laser-turret':8},idle=auto,limit=150); lay(HOT)
FLY="p.schedule={current=1,records={{station='vulcanus',wait_conditions={{type='time',compare_type='and',ticks=600}}},{station='nauvis',wait_conditions={{type='time',compare_type='and',ticks=600}}}}} p.paused=false"
flown=0
k=0
while True:
    n=wants(); lack,m=fix(); S=g.stock(); k+=1
    A=aboard(); rounds=A.get('firearm-magazine',0)+A.get('iron-plate',0)/4
    if not need() and not flown and A.get('firearm-magazine',0)>=1300: o.wire(W); g.save('b56fly'); break
    if lack.get('assembling-machine-2') or lack.get('small-electric-pole'): shop.make({i:lack.get(i,0) for i in('assembling-machine-2','passive-provider-chest','small-electric-pole')},idle=auto,limit=90); lack,m=fix(); S=g.stock()
    eu=sum(max(0,n.get(i,0)-S.get(i,0))*q for i,q in(('asteroid-collector',8),('crusher',10),('thruster',5)))
    w_=Counter({i:min(v,50) for i,v in n.items() if i not in EXTRA}); w_.update({q:min(v,20) for q,v in lack.items() if q not in('rocket-silo','cargo-landing-pad') and not (q=='roboport' and S.get('advanced-circuit',0)<45)})
    w_['piercing-rounds-magazine']+=100; w_['firearm-magazine']+=200
    if eu and S.get('electric-engine-unit',0)<eu: w_['electric-engine-unit']=eu
    if S.get('battery',0)>=24 and S.get('laser-turret',0)<8: w_['laser-turret']=8
    shop.make(dict(w_),idle=auto,limit=220)
    lay(HOT)
    if k%4==0: labpacks(g,'space-science-pack',200)
    info(k,'lack',dict(lack),'left',n,aboard(),g.queue()); g.save('b56'+'wxyz'[k%4])
g.save('b56')
