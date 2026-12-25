# from b57z9: blue packs by hand-carried circuits, the plastic plants again, more plates up, then the flight: the wide wings' ghosts off, fast hand for the round maker, the northern field's lasers on the base's north side, then all as in b49
SV='b57'; LIB5=True; exec(open('boot49.py').read()); exec(open('posts.py').read()); SWAP=False
DROP=lambda e:(e['y']<-104 and e['n']!='small-electric-pole') or (e['y']<-30 and e['x']>262 and e['n']!='gun-turret')      # the far fields took every robot for their belts; 14,000 iron and 6,000 copper lie in store
EXTRA={'iron-plate':int(os.environ.get('PLATES','1900'))}; auto=Auto(); st.st=Study(g,['planet-discovery-gleba','planet-discovery-fulgora'],('automation','logistic','chemical','space')); st()
def aboard(): return {k:v for k,v in o.hold().items() if k in('firearm-magazine','iron-plate','iron-ore')}
def lay(places):
    '''lasers ordered, not waited for'''
    for x,y,k_ in places:
        if g.stock().get('laser-turret',0)<4: return
        if int(g.lua(f"rcon.print(#s.find_entities_filtered{{name='laser-turret',force=f,position={{{x},{y}}},radius=5}})"))>=3: continue
        L=group(g,x,y,1,skip=OCC); order(g,L); g.say('laid',x,y,len(L))
HOT=[(92,-34,1),(100,-38,1),(112,-36,1),(-14,-62,1),(124,-38,1),(84,-38,1),(150,72,1),(140,-38,1),(222,-22,1),(-8,-76,1),(168,-40,1),(244,8,1),(190,-40,1),(-66,30,1),(110,86,1),(252,42,1)]
def blue(n):
    '''circuits from the store into the blue pack benches'''
    L=[l.split() for l in g.lua("for _,e in pairs(s.find_entities_filtered{type='assembling-machine',force=f}) do local r=e.get_recipe() if r and r.name=='chemical-science-pack' then rcon.print(math.floor(e.position.x)..' '..math.floor(e.position.y)..' '..e.get_inventory(defines.inventory.crafter_input).get_item_count('advanced-circuit')) end end").split('\n') if l.strip()]
    have=g.stock().get('advanced-circuit',0)
    for x,y,k_ in L:
        if int(k_)<6 and have>=n: g.carry('advanced-circuit',n,int(x),int(y)); have-=n
    return len(L),have
g.say('blue',blue(18)); cp=[e for e in miss() if e['n']=='chemical-plant']; g.say('plastic',len(cp),g.build(cp)); sent['iron-plate']=0
FLY="p.schedule={current=1,records={{station='vulcanus',wait_conditions={{type='time',compare_type='and',ticks=600}}},{station='nauvis',wait_conditions={{type='time',compare_type='and',ticks=600}}}}} p.paused=false"
flown=0; MAGS=int(os.environ.get('MAGS','1300'))
k=0
while True:
    n=wants(); lack,m=fix(); S=g.stock(); k+=1
    A=aboard(); rounds=A.get('firearm-magazine',0)+A.get('iron-plate',0)/4
    if not need() and not flown and A.get('firearm-magazine',0)>=MAGS: o.wire(W); g.save('b57fly'); break
    if lack.get('assembling-machine-2') or lack.get('small-electric-pole'): shop.make({i:lack.get(i,0) for i in('assembling-machine-2','passive-provider-chest','small-electric-pole')},idle=auto,limit=90); lack,m=fix(); S=g.stock()
    eu=sum(max(0,n.get(i,0)-S.get(i,0))*q for i,q in(('asteroid-collector',8),('crusher',10),('thruster',5)))
    w_=Counter({i:min(v,50) for i,v in n.items() if i not in EXTRA}); w_.update({q:min(v,20) for q,v in lack.items() if q not in('rocket-silo','cargo-landing-pad') and not (q=='roboport' and S.get('advanced-circuit',0)<45)})
    w_['piercing-rounds-magazine']+=100; w_['firearm-magazine']+=200
    if eu and S.get('electric-engine-unit',0)<eu: w_['electric-engine-unit']=eu
    if S.get('battery',0)>=24 and S.get('laser-turret',0)<8: w_['laser-turret']=8
    shop.make(dict(w_),idle=auto,limit=220)
    lay(HOT); blue(18)
    if k%8==0: labpacks(g,'space-science-pack',200)
    info(k,'lack',dict(lack),'left',n,aboard(),g.queue()); g.save('b57'+'wxyz'[k%4])
g.save('b57')
