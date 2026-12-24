"""The workshop: a few assemblers fed by hand (item requests carried by construction robots), each with a hand into a provider chest."""
from game import *
class Shop:
    def __init__(s,g,places): s.g=g; s.p=list(places); s.job={}; s.pull=[]; s.fix={}; s.raws=RAWS   # fix: recipe -> the machines (numbers in p) that alone can make it
    def state(s):
        t=';'.join(f'{x+1.5},{y+1.5}' for x,y in s.p)
        return s.g.js(f"local o={{}} for x,y in ('{t};'):gmatch('([^,;]+),([^,;]+);') do local e=s.find_entities_filtered{{position={{tonumber(x),tonumber(y)}},type='assembling-machine',force=f}}[1] "
          "if e then local q=e.get_recipe() local pr=0 for _,p in pairs(s.find_entities_filtered{type='item-request-proxy',position=e.position}) do pr=pr+1 end o[#o+1]={r=q and q.name or '',c=e.is_crafting(),o=e.get_output_inventory().get_item_count(),i=e.get_inventory(defines.inventory.crafter_input) and e.get_inventory(defines.inventory.crafter_input).get_item_count() or 0,p=pr,f=e.products_finished,n=e.name} else o[#o+1]={} end end rcon.print(helpers.table_to_json(o))")
    def fetch(s,lack):
        '''robots empty the plain chests that hold what is lacking'''
        g=s.g
        for i in {p[2] for p in s.pull}:
            n=int(lack.get(i,0))
            for x,y,k in s.pull:
                if k==i and n>0:
                    z=g.carry(i,n+20,x,y,'out'); n-=z.get('asked',0)
        for _ in range(12):
            g.run(10); st=g.stock()
            if all(st.get(i,0)>=lack.get(i,0) for i in {p[2] for p in s.pull}): break
    def plan(s,want,stock):
        """[(recipe, crafts)] deepest first, taking what is in stock"""
        have=dict(stock); jobs={}; order=[]; lack={}
        def need(i,n,depth=0):
            k=min(have.get(i,0),n); have[i]=have.get(i,0)-k; n-=k
            if n<=0: return
            r=REC.get(i)
            if not r or i in s.raws: lack[i]=lack.get(i,0)+n; return
            y=sum(o[1] for o in r['o'] if o[0]==i); c=int(-(-n//y))
            for a,m,z in r['i']:
                if z=='item': need(a,m*c,depth+1)
            jobs[i]=jobs.get(i,0)+c
            if i in order: order.remove(i)
            order.append(i)
            have[i]=have.get(i,0)+c*y-n
        for i,n in want.items(): need(i,n)
        return [(i,jobs[i]) for i in order],lack
    def make(s,want,limit=3600,tick=2,idle=None,quiet=True):
        """make these over and above the stock (want = numbers wished for in stock when done)"""
        want={i:n for i,n in want.items() if i not in ('rocket-silo','space-platform-starter-pack')}
        g=s.g; st=g.stock(); jobs,lack=s.plan(want,st); t=0
        if any(i in lack for _,_,i in s.pull): s.fetch(lack); st=g.stock(); jobs,lack=s.plan(want,st)
        no={i for i in lack if i not in MINED|{p[2] for p in s.pull}}
        off=set(g.lua("local o='' for _,n in pairs{"+','.join("'"+r+"'" for r,_ in jobs)+"} do if f.recipes[n] and not f.recipes[n].enabled then o=o..n..' ' end end rcon.print(o)").split()) if jobs else set()
        if off: g.say('  not known yet:',off)
        no|=off
        def dead(r): return r in no or any(dead(a) for a,_,z in REC[r]['i'] if z=='item' and (a in dict(jobs) or a in no))
        gone=[r for r,_ in jobs if dead(r)]
        if lack or gone: g.say('  shop lacks',lack,'so not made: '+str(gone) if gone else 'waits for it')
        jobs=[j for j in jobs if j[0] not in gone]
        def split(jobs):
            todo=[]
            for r,c in jobs:
                m=min([200]+[STACK.get(a,50)//k for a,k,z in REC[r]['i'] if z=='item']+[max(1,STACK.get(r,50)//int(REC[r]['o'][0][1]))]); m=max(1,min(m,max(5,-(-c//max(1,len(s.p)//2)))))
                while c>0: todo.append((r,min(c,m))); c-=m
            return todo
        todo=split(jobs); stall=0; still={}; again=False; plans=4
        run={}
        while todo or run:
            S=s.state(); st=g.stock()
            for i,n in g.owed().items(): st[i]=st.get(i,0)-n
            for k,(r,c,f0) in list(run.items()):
                q=S[k]
                if q and q['f']-f0>=c and q['o']==0 and not q['c']: del run[k]; still.pop(k,None)
                elif not q or q['f']<f0 or not(q['c'] or q['o'] or q['i'] or q['p']):      # smashed and rebuilt, or robbed: 20 s of grace, then the rest is planned again
                    still[k]=still.get(k,0)+tick
                    if still[k]>=(20 if q and q['f']>=f0 else 4): del run[k]; still.pop(k); again=True
                else: still.pop(k,None)
            if again and not run and plans>0:
                again=False; plans-=1; jobs,lack=s.plan(want,g.stock()); todo=split([j for j in jobs if j[0] not in gone])
            for k in range(len(s.p)):
                if k in run or not S[k] or S[k]['o'] or S[k]['c'] or S[k]['i'] or S[k]['p']: continue
                for j,(r,c) in enumerate(todo):
                    if (k in s.fix[r] if r in s.fix else not any(k in v for v in s.fix.values())) and all(st.get(a,0)>=m*c for a,m,z in REC[r]['i'] if z=='item'):
                        x,y=s.p[k]
                        if S[k]['r']!=r: g.recipe(x+1,y+1,r)
                        for a,m,z in REC[r]['i']:
                            if z!='item': continue
                            z=g.carry(a,int(m*c),x+1,y+1); st[a]=st.get(a,0)-m*c
                            if not z.get('ok') or z['asked']<m*c: g.say('  carry',r,a,m*c,z)
                        run[k]=(r,c,S[k]['f']); todo.pop(j); break
            if todo and not run:
                stall+=tick
                if stall>=30 and plans<=0: break
                if stall>=30:      # others took what the plan counted on: plan again from what lies there now
                    stall=0; plans-=1; jobs,lack=s.plan(want,g.stock()); todo=split([j for j in jobs if j[0] not in gone])
            else: stall=0
            g.run(tick); t+=tick
            if idle: idle()
            if t>limit:
                g.say('  shop out of time; left',todo[:8],run,{a:st.get(a,0) for r,c in todo[:3] for a,_,z in REC[r]['i'] if z=='item'}); return False
        g.run(4); return True
MINED={'iron-plate','copper-plate','stone','coal'}
RAWS={'iron-plate','copper-plate','stone','coal','steel-plate','stone-brick','iron-ore','copper-ore','wood','plastic-bar','sulfur','advanced-circuit','battery','electric-engine-unit','processing-unit'}
from collections import Counter
def bill(ents): 
    c=Counter()
    for e in ents: c[SIZE[e['n']][3]]+=1
    return dict(c)
def lacking(g,ents):
    """what storage lacks for these and for the ghosts that already wait"""
    b=Counter(bill(ents)); 
    for k,v in g.ghosts().items(): b[SIZE.get(k,[0,0,0,k])[3]]+=v
    st=g.stock(); return {k:v for k,v in b.items() if st.get(k,0)<v},st
def raise_stage(g,shop,name,W,idle=None,wait=1500,parts=None):
    """clear what makes way, make what is missing in the workshop, order the stage built and wait for it"""
    es=parts if parts is not None else W.stages[name]
    if W.gone.get(name) and parts is None:
        here={(q['n'],q['t'],q['d']) for q in es}
        for e in W.gone[name]:
            if (e['n'],e['t'],e['d']) not in here: g.lua(f"local e=s.find_entity('{e['n']}',{{{e['x']},{e['y']}}}) if e then e.order_deconstruction(f) end")
        for _ in range(40):
            g.run(5)
            if g.lua("local n=0 for _,e in pairs(s.find_entities_filtered{to_be_deconstructed=true,force=f}) do n=n+1 end rcon.print(n)")=='0': break
    idle and idle(); k,st=lacking(g,es)
    m=g.build(es); t=0
    def left():
        k=set(g.check(es,real=True)); return [e for e in es if f"{e['n']}@{e['x']},{e['y']}" in k and e['n']!='rocket-silo']
    for turn in range(8):
        L=left()
        if not L: break
        st=g.stock(); k={i:n for i,n in bill(L).items() if st.get(i,0)<n}
        if k: g.say(name,'to make',k); shop.make(k,idle=idle)
        n0=None; same=0
        while t<wait and same<60:
            L=left()
            if not L: break
            same=same+5 if len(L)==n0 else 0; n0=len(L)
            g.run(5); t+=5; idle and idle()
        m=g.check(es) if turn<2 else []
        if m: g.build([e for e in es if f"{e['n']}@{e['x']},{e['y']}" in m]); g.run(20)
    L=left(); g.say(name,'stands' if not L else f'waits on {bill(L)}')
    return not L

class Study:
    """keeps the research queue full from a list; names whose groundwork is missing wait"""
    def __init__(s,g,names,packs=('automation','logistic')): s.g=g; s.names=list(names); s.packs=set(packs)
    def __call__(s):
        t=';'.join(n for n in s.names if all(u.split('-science')[0] in s.packs for u in TECH[n]['u']))
        s.g.lua(f"local q=#f.research_queue for n in ('{t};'):gmatch('([^;]+);') do if q>=7 then break end local t=f.technologies[n] if t and not t.researched then local dup=false for _,k in pairs(f.research_queue) do if k.name==n then dup=true end end if not dup and f.add_research(n) then q=#f.research_queue end end end")
BLUE="advanced-oil-processing lubricant electric-engine robotics construction-robotics processing-unit low-density-structure advanced-material-processing-2 rocket-fuel logistic-robotics worker-robots-speed-2 rocket-silo".split()
PATH="military-3 physical-projectile-damage-3 weapon-shooting-speed-3 physical-projectile-damage-4 weapon-shooting-speed-4 logistic-science-pack fast-inserter steel-processing logistics military gun-turret stone-wall automation-2 electric-energy-distribution-1 engine advanced-material-processing fluid-handling oil-gathering military-2 oil-processing sulfur-processing plastics advanced-circuit chemical-science-pack research-speed-1 military-science-pack battery physical-projectile-damage-1 weapon-shooting-speed-1 flammables logistics-2 concrete modules research-speed-2 laser processing-unit advanced-oil-processing low-density-structure advanced-material-processing-2 lubricant laser-turret rocket-fuel electric-engine robotics construction-robotics worker-robots-speed-2 logistic-robotics rocket-silo repair-pack radar solar-energy electric-energy-accumulators physical-projectile-damage-2 weapon-shooting-speed-2 efficiency-module mining-productivity-1 research-speed-3 mining-productivity-2 electric-energy-distribution-2 research-speed-4 landfill uranium-mining nuclear-power".split()

def ammo(g,shop,guns,least=10,item='firearm-magazine',idle=None):
    """robots fill every turret that holds fewer than `least` magazines; the workshop makes what is missing"""
    t=';'.join(f'{x+1},{y+1}' for x,y in guns)
    a=g.lua(f"for x,y in ('{t};'):gmatch('([^,;]+),([^,;]+);') do local e=s.find_entity('gun-turret',{{tonumber(x),tonumber(y)}}) rcon.print(e and e.get_inventory(defines.inventory.turret_ammo).get_item_count() or -1) end").split()
    low=[(p,least-int(n)) for p,n in zip(guns,a) if 0<=int(n)<least/2]
    if not low: return 0
    need=sum(n for _,n in low); st=g.stock().get(item,0)
    if st<need: shop.make({item:need+40},idle=idle)
    for (x,y),n in low: g.carry(item,n,x,y)
    return len(low)
def losses(g):
    return int(g.lua("local n=0 for k,v in pairs(f.get_kill_count_statistics('nauvis').output_counts) do n=n+v end rcon.print(n)"))

def wet(shop,WETP):
    """the wet workshop joins the benches: its machines stand by a pipe and keep their recipes"""
    shop.raws=RAWS-{'electric-engine-unit','battery'}
    for r,ps in WETP.items():
        shop.fix[r]=[]
        for p in ps: shop.p.append(p); shop.fix[r].append(len(shop.p)-1)
    shop.raws=shop.raws|{'engine-unit','low-density-structure'}
    return shop
def load(g,x,y,items,idle=None,wait=900):
    """fill a chest with a load, each kind in slots of its own; waits until it lies there"""
    k=0
    for i,n in items.items():
        while n>0:
            m=min(n,STACK[i]); g.carry(i,m,x,y,slot=k); k+=1; n-=m
    t=0
    while t<wait:
        g.run(5); t+=5; idle and idle()
        a=g.js(f"local e=s.find_entities_filtered{{position={{{x}+0.5,{y}+0.5}},type={{'container','logistic-container'}}}}[1] local o={{}} for _,q in pairs(e.get_inventory(1).get_contents()) do o[q.name]=q.count end rcon.print(helpers.table_to_json({{c=o}}))")['c'] or {}
        if g.lua(f"rcon.print(#s.find_entities_filtered{{type='item-request-proxy',position={{{x}+0.5,{y}+0.5}}}})")=='0': return True
    return False
class Watch:
    """what runs beside every play: research, rounds for the turrets, spares off three benches of its own; called every few seconds of the game"""
    KEEP=[('firearm-magazine',50,500),('iron-gear-wheel',50,200),('gun-turret',5,30),('piercing-rounds-magazine',25,600),('piercing-rounds-magazine',25,600),('gun-turret',5,30),('repair-pack',20,100)]
    def __init__(s,g,st,places,every=60): s.g=g; s.st=st; s.p=places; s.t=0; s.every=every; s.keep=list(s.KEEP); s.lab=0
    def __call__(s):
        t=s.g.tick/60
        if t-s.t<s.every: return
        s.t=t; s.st(); s.rounds(); s.spares()
    def spares(s):
        g=s.g; st=g.stock()
        for (x,y),(r,n,k) in zip(s.p,s.keep):
            if st.get(r,0)>=k: continue
            a=g.lua(f"local e=s.find_entities_filtered{{position={{{x}+1.5,{y}+1.5}},type='assembling-machine'}}[1] if e then local q=e.get_recipe() rcon.print((q and q.name or '-')..' '..#s.find_entities_filtered{{type='item-request-proxy',position=e.position}}..' '..e.get_inventory(defines.inventory.crafter_input).get_item_count()) end").split()
            if len(a)<3 or a[1]!='0': continue
            if a[0]!=r: g.recipe(x+1,y+1,r)
            if int(a[2])>=sum(m*n for i,m,z in REC[r]['i'])//2: continue
            for i,m,z in REC[r]['i']: g.carry(i,int(m*n),x+1,y+1)
    def rounds(s,least=10):
        g=s.g
        a=g.lua("for _,e in pairs(s.find_entities_filtered{name='gun-turret',force=f}) do local v=e.get_inventory(defines.inventory.turret_ammo) local n=v.get_item_count() if n<6 and #s.find_entities_filtered{type='item-request-proxy',position=e.position}==0 then rcon.print(math.floor(e.position.x)..' '..math.floor(e.position.y)..' '..n) end end").split('\n')
        S=g.stock(); st=S.get('firearm-magazine',0); pr=S.get('piercing-rounds-magazine',0)
        for l in sorted((l for l in a if l.strip()),key=lambda l:int(l.split()[2])):
            x,y,n=map(int,l.split())
            if n==0 and pr>=least: g.carry('piercing-rounds-magazine',least,x,y); pr-=least; continue
            if st<least-n: continue
            g.carry('firearm-magazine',least-n,x,y); st-=least-n
        s.empty=len(a)
SPARES={'repair-pack':200,'small-electric-pole':20,'medium-electric-pole':6}
def labpacks(g,item,n):
    """robots carry packs to the labs, the same to each"""
    L=[l.split() for l in g.lua("for _,e in pairs(s.find_entities_filtered{name='lab',force=f}) do rcon.print(math.floor(e.position.x)..' '..math.floor(e.position.y)) end").split('\n')]
    k=-(-n//len(L)); left=n
    for x,y in L:
        m=min(k,left); left-=m
        if m: g.carry(item,m,int(x),int(y))
def more_robots(g,shop,n,idle=None):
    """construction robots out of the workshop, carried into the first ports"""
    shop.make({'construction-robot':n},idle=idle,limit=7200); have=g.stock().get('construction-robot',0); g.say('robots made',have)
    k=0
    for x,y in ((172,14),(142,-14),(92,-14),(44,-8)):
        if have>0: z=g.carry('construction-robot',min(50,have),x-1,y-1); have-=z.get('asked',0)
    for _ in range(30):
        g.run(10); idle and idle()
        if not g.stock().get('construction-robot',0): break
    g.say(g.robots())
def front(g,chests,n_guns,n_rounds,idle=None):
    """guns and rounds carried to the depot beforehand"""
    (a,b),(c,d)=chests[:2]; load(g,a,b,{'gun-turret':n_guns},idle,300); load(g,c,d,{'firearm-magazine':n_rounds},idle,300)
