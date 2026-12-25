# from b47: everything at once. The silo loads and launches by itself beside the workshop; the base's repairs share the benches; white packs to the labs
LIB4=True; exec(open('boot48.py').read()); DROP=lambda e:e['y']<-104 and e['n']!='small-electric-pole'
EXTRA={'iron-plate':2000,'firearm-magazine':200}; ORDER=[FL,'thruster','asteroid-collector','crusher','chemical-plant']; sent=Counter(); SV=globals().get('SV','b49')
def wants():
    n=need(); 
    for i,m in EXTRA.items():
        if m>sent[i]: n[i]=m-sent[i]
    return n
class Auto:
    """rocket ready -> the next load that lies in stock -> launch; one step a call"""
    def __init__(s): s.c=None; s.t=0; s.k=0
    def __call__(s):
        stoke(); now=g.tick/60
        if now<s.t: return
        if s.c is None:
            if si.ready()[0]!='true': return
            n=wants(); S=g.stock(); n={i:min(m,S.get(i,0)) for i,m in n.items()}; n={i:m for i,m in n.items() if m>0}; c=loads(n)
            if not c or (sum(m*WT[i] for i,m in c.items())<6e5 and any(k not in EXTRA for k in wants()) and now-s.t<300): return
            j=0
            for i,m in c.items():
                while m>0: q=min(m,STACK[i]); g.carry(i,q,si.x,si.y,inv=si.INV,name='rocket-silo',slot=j); m-=q; j+=1
            s.c=c; s.t=now+10; g.say('loading',c)
        else:
            a=si.cargo()
            if all(a.get(i,0)>=m for i,m in s.c.items()) or (now-s.t>240 and sum(a.get(i,0)*WT[i] for i in s.c)>5e5) or now-s.t>600:
                r=si.lua(f"local h for _,p in pairs(f.platforms) do if p.valid and p.name=='{SH}' then h=p.hub end end for _,q in pairs(s.find_entities_filtered{{type='item-request-proxy',position=si.position}}) do q.destroy() end rcon.print(tostring(si.launch_rocket({{type=defines.cargo_destination.station,station=h}})))")
                g.say('launch',r,a); s.k+=1
                for i,m in a.items():
                    if i in EXTRA: sent[i]+=m
                s.c=None; s.t=now+75; o.tiles(W); o.build(W); o.wire(W); g.save(SV+'abcdefgh'[s.k%8])
def missing(): return [e for e in miss() if e['n']!='chemical-plant' and not (e['x']<2 and e['y']>63) and not (e['x']<-34 and 18<e['y']<46) and not DROP(e)]
FIRST=('offshore-pump','pipe','pipe-to-ground','boiler','steam-engine','roboport','rocket-silo','medium-electric-pole','small-electric-pole','assembling-machine-2','passive-provider-chest','inserter')
def fix():
    '''puts up again what storage holds; returns what it lacks'''
    if int(g.power().split()[-1])<40: g.say('POWER LOST',g.power()); raise SystemExit
    m=missing(); S=g.stock(); now=[]; lack=Counter()
    for e in sorted(m,key=lambda e:(e['n'] not in FIRST,e['n']=='gun-turret',(e['x']-226)**2+(e['y']-12)**2 if e['n']=='gun-turret' else 0)):
        i=SIZE[e['n']][3]
        if S.get(i,0)>0: S[i]-=1; now.append(e)
        else: lack[i]+=1
    g.lua("for _,e in pairs(s.find_entities_filtered{type='entity-ghost',force=f}) do if e.ghost_name~='spidertron' then e.destroy() end end")
    if now: g.build(now)
    return lack,bill(m)
if __name__=='__main__' and not globals().get('LIB5'):
    st.st=Study(g,['planet-discovery-vulcanus','planet-discovery-gleba','planet-discovery-fulgora'],('automation','logistic','chemical','space')); auto=Auto(); st()
    g.lua("for _,p in pairs(s.find_entities_filtered{type='item-request-proxy',area={{0,-8},{14,6}}}) do p.destroy() end")
    labpacks(g,'space-science-pack',800); shop.fetch({'processing-unit':700,'low-density-structure':700,'steel-plate':1500}); g.say('wanted aboard',wants())
    if g.stock().get('laser-turret',0)>=4: guard([(-14,-62,1)])
    while True:
        n=wants(); lack,m=fix()
        if not n: break
        S=g.stock(); eu=sum(max(0,n.get(i,0)-S.get(i,0))*q for i,q in(('asteroid-collector',8),('crusher',10),('thruster',5)))
        first={k:min(v,20 if k=='gun-turret' else v) for k,v in lack.items() if k!='rocket-silo'}
        w_=Counter(first); w_.update({k:(min(v,50) if k==FL else v) for k,v in n.items() if k not in EXTRA}); w_['piercing-rounds-magazine']+=100; w_['firearm-magazine']+=200
        if eu and S.get('electric-engine-unit',0)<eu: w_['electric-engine-unit']=eu
        shop.make(dict(w_),idle=auto,limit=240)
        info('lack',dict(lack),'left',n,g.queue())
    g.save('b49')
