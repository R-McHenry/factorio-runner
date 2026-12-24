"""Nests taken by guns: blocks of loaded turrets, each set 14 or so cells short of the nearest nest or worm, by robots alone."""
from bench import *
def foes(g,b):
    return [(n,float(x),float(y)) for n,x,y in (l.split() for l in g.lua(f"for _,e in pairs(s.find_entities_filtered{{area={{{{{b[0]},{b[1]}}},{{{b[2]},{b[3]}}}}},force='enemy',type={{'turret','unit-spawner'}}}}) do rcon.print(e.name..' '..e.position.x..' '..e.position.y) end").split('\n') if l.strip())]
def block(g,x,y,n,rounds=10,spread=9):
    """n turrets on free ground nearest x,y, two cells each; rounds come with them"""
    a=g.lua(f"local c={{}} for i={int(x)-spread},{int(x)+spread} do for j={int(y)-spread},{int(y)+spread} do if (i+j)%1==0 and s.can_place_entity{{name='gun-turret',position={{i,j}},force=f,build_check_type=defines.build_check_type.manual}} then c[#c+1]=i..','..j end end end rcon.print(table.concat(c,' '))").split()
    P=sorted((tuple(map(int,q.split(','))) for q in a),key=lambda p:(p[0]-x)**2+(p[1]-y)**2); T=[]
    for p in P:
        if all(abs(p[0]-q[0])>=2 or abs(p[1]-q[1])>=2 for q in T): T.append(p)
        if len(T)==n: break
    for i,j in T:
        g.lua(f"s.create_entity{{name='entity-ghost',inner_name='gun-turret',position={{{i},{j}}},force=f}}")
        g.carry('firearm-magazine',rounds,i-1,j-1)
    return T
def alive(g,T): return int(g.lua("local n=0 for _,p in pairs{"+','.join(f'{{{x},{y}}}' for x,y in T)+"} do if s.find_entity('gun-turret',p) then n=n+1 end end rcon.print(n)"))
def clear(g,T):
    """the block's ghosts go: a lost gun is not to be built again under fire"""
    g.lua("for _,p in pairs{"+','.join(f'{{{x},{y}}}' for x,y in T)+"} do for _,e in pairs(s.find_entities_filtered{position=p,ghost_name='gun-turret'}) do e.destroy() end end")
def raid(g,box,home,step=12,hold=14,n=14,idle=None,turns=60,stock=30,shop=None,quiet=60,depot=None,camp=True,keep=4,store=None):
    """a camp at home, then blocks each `step` beyond the last that held, until every nest is within `hold` of one and dead"""
    mine=[]; adv=step; P=home; first=camp
    for k in range(turns):
        F=foes(g,box)
        if not F: g.say('nothing left of the nests'); break
        st=(store or g.stock)()
        if shop and (st.get('gun-turret',0)<n or st.get('firearm-magazine',0)<n*12):
            shop.make({'gun-turret':stock,'firearm-magazine':1200},idle=idle)
            if depot: front(g,depot,stock-5,900,idle)
            st=(store or g.stock)()
        for _ in range(24):
            if st.get('gun-turret',0)>=n: break
            g.run(10); idle and idle(); st=(store or g.stock)()
        t=min(F,key=lambda q:(q[1]-P[0])**2+(q[2]-P[1])**2); d=max(1e-6,((t[1]-P[0])**2+(t[2]-P[1])**2)**.5)
        m=0 if first else max(0,min(adv,d-hold+2)); c=(P[0]+(t[1]-P[0])*m/d,P[1]+(t[2]-P[1])*m/d)
        T=block(g,*c,n,12)
        for i in range(80):
            g.run(3)
            if g.lua("local n=0 for _,p in pairs{"+','.join(f'{{{x},{y}}}' for x,y in T)+"} do if s.find_entities_filtered{position=p,ghost_name='gun-turret'}[1] then n=n+1 end end rcon.print(n)")=='0' and i>2: break
        clear(g,T); b=alive(g,T); idle and idle(); 
        for i in range(quiet//5):
            g.run(5); clear(g,T)
            if t not in foes(g,box) and i>2: break
        a=alive(g,T); F2=foes(g,box)
        g.say('block',k,[round(v) for v in c],'for',t[0],[round(v) for v in t[1:]],f'at {d-m:.0f}','built',b,'standing',a,'of',len(T),'foes',len(F),'->',len(F2),'stock',st.get('gun-turret',0),st.get('firearm-magazine',0))
        if a>=n*.4: P=c; first=False; adv=step; mine.append(T)
        else: adv=max(4,adv*.7); mine.append(T)
        idle and idle()
        if len(mine)>keep:
            for x,y in mine.pop(1 if camp else 0): g.lua(f"local e=s.find_entity('gun-turret',{{{x},{y}}}) if e then e.order_deconstruction(f) end")
    return mine
