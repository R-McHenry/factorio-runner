"""The workshop: a few assemblers fed by hand (item requests carried by construction robots), each with a hand into a provider chest."""
from game import *
class Shop:
    def __init__(s,g,places): s.g=g; s.p=list(places); s.job={}; s.dead=0
    def state(s):
        t=';'.join(f'{x+1.5},{y+1.5}' for x,y in s.p)
        return s.g.js(f"local o={{}} for x,y in ('{t};'):gmatch('([^,;]+),([^,;]+);') do local e=s.find_entities_filtered{{position={{tonumber(x),tonumber(y)}},type='assembling-machine',force=f}}[1] "
          "if e then local q=e.get_recipe() local pr=0 for _,p in pairs(s.find_entities_filtered{type='item-request-proxy',position=e.position}) do pr=pr+1 end o[#o+1]={r=q and q.name or '',c=e.is_crafting(),o=e.get_output_inventory().get_item_count(),i=e.get_inventory(defines.inventory.crafter_input) and e.get_inventory(defines.inventory.crafter_input).get_item_count() or 0,p=pr,f=e.products_finished,n=e.name} else o[#o+1]={} end end rcon.print(helpers.table_to_json(o))")
    def plan(s,want,stock):
        """[(recipe, crafts)] deepest first, taking what is in stock"""
        have=dict(stock); jobs={}; order=[]; lack={}
        def need(i,n,depth=0):
            k=min(have.get(i,0),n); have[i]=have.get(i,0)-k; n-=k
            if n<=0: return
            r=REC.get(i)
            if not r or i in RAWS: lack[i]=lack.get(i,0)+n; return
            y=sum(o[1] for o in r['o'] if o[0]==i); c=int(-(-n//y))
            for a,m,_ in r['i']: need(a,m*c,depth+1)
            jobs[i]=jobs.get(i,0)+c
            if i in order: order.remove(i)
            order.append(i)
            have[i]=have.get(i,0)+c*y-n
        for i,n in want.items(): need(i,n)
        return [(i,jobs[i]) for i in order],lack
    def make(s,want,limit=3600,tick=2,idle=None,quiet=True):
        """make these over and above the stock (want = numbers wished for in stock when done)"""
        g=s.g; st=g.stock(); jobs,lack=s.plan(want,st); t=0
        no={i for i in lack if i not in MINED}
        def dead(r): return r in no or any(dead(a) for a,_,_ in REC[r]['i'] if a in dict(jobs) or a in no)
        gone=[r for r,_ in jobs if dead(r)]
        if lack: g.say('  shop lacks',lack,'so not made: '+str(gone) if gone else 'waits for it')
        jobs=[j for j in jobs if j[0] not in gone]
        todo=[]
        for r,c in jobs:
            m=min([200]+[STACK.get(a,50)//k for a,k,_ in REC[r]['i']]+[max(1,STACK.get(r,50)//int(REC[r]['o'][0][1]))]); m=max(1,min(m,max(5,-(-c//max(1,len(s.p)//2)))))
            while c>0: todo.append((r,min(c,m))); c-=m
        run={}
        while todo or run:
            S=s.state(); st=g.stock()
            for k,(r,c,f0) in list(run.items()):
                q=S[k]
                if q and q['f']-f0>=c and q['o']==0 and not q['c']: del run[k]
            for k in range(len(s.p)):
                if k in run or not S[k] or S[k]['o'] or S[k]['c'] or S[k]['i'] or S[k]['p']: continue
                for j,(r,c) in enumerate(todo):
                    if all(st.get(a,0)>=m*c for a,m,_ in REC[r]['i']):
                        x,y=s.p[k]
                        if S[k]['r']!=r: g.recipe(x+1,y+1,r)
                        for a,m,_ in REC[r]['i']:
                            z=g.carry(a,int(m*c),x+1,y+1); st[a]=st.get(a,0)-m*c
                            if not z.get('ok') or z['asked']<m*c: g.say('  carry',r,a,m*c,z)
                        run[k]=(r,c,S[k]['f']); todo.pop(j); break
            g.run(tick); t+=tick
            if idle: idle()
            if t>limit:
                g.say('  shop out of time; left',todo[:8],run,{a:st.get(a,0) for r,c in todo[:3] for a,_,_ in REC[r]['i']}); return False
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
def raise_stage(g,shop,name,W,idle=None,wait=900,parts=None):
    """make what is missing in the workshop, then order the stage built and wait for it"""
    es=parts if parts is not None else W.stages[name]; k,st=lacking(g,es)
    if k: g.say(name,'to make',{a:(n,st.get(a,0)) for a,n in k.items()}); shop.make(k,idle=idle)
    if W.gone.get(name) and parts is None:
        for e in W.gone[name]:
            if e['n'] not in [q['n'] for q in es if q['t']==e['t']]: g.lua(f"local e=s.find_entity('{e['n']}',{{{e['x']},{e['y']}}}) if e then e.order_deconstruction(f) end")
        for _ in range(30):
            g.run(5)
            if g.lua("local n=0 for _,e in pairs(s.find_entities_filtered{to_be_deconstructed=true,force=f}) do n=n+1 end rcon.print(n)")=='0': break
    m=g.build(es); t=0
    if m: g.run(60); g.build([e for e in es if f"{e['n']}@{e['x']},{e['y']}" in m])
    n0=None; same=0
    while t<wait and same<90:
        gh=g.ghosts()
        if not gh: break
        same=same+5 if gh==n0 else 0; n0=gh
        g.run(5); t+=5; idle and idle()
    gh=g.ghosts(); g.say(name,'stands' if not gh else f'waits on {g.short() or gh}')
    return not gh
