"""Things that fly: drawn in worlds of their own, tiles first. The hub stands on -4..3."""
from fac import *
from game import Game
MPO='medium-electric-pole'
class Deck(World):
    def __init__(w): super().__init__(ground=None); w.floor=set(); w.wired=[]; w.begin('deck'); [w.occ.__setitem__(c,dict(n='hub',t=c,d=0)) for c in box(-4,-4,3,3)]; w.floor|=box(-4,-4,3,3)
    def put(w,n,x,y,d=0,**kw):
        e=super().put(n,x,y,d,**kw); t=set(w.tiles(n,x,y,d))
        if n=='asteroid-collector': v=V[d]; t={c for c in t if (c[0]-(x+1))*v[0]+(c[1]-(y+1))*v[1]<=0}      # its mouth hangs over nothing
        w.floor|=t; return e
    def hand(w,x,y,drop,when=None,only=None,n='inserter'):
        """an inserter; when=(item,'<',n) looks at what the hub holds"""
        kw={}
        if only: kw.update(use_filters=True,filters=[{'index':1,'name':only,'quality':'normal','comparator':'='}])
        if when: kw['control_behavior']={'circuit_enabled':True,'circuit_condition':{'first_signal':{'type':'item','name':when[0]},'comparator':when[1],'constant':when[2]}}; w.wired.append((x+.5,y+.5,n))
        return w.ins(x,y,drop,n,**kw)
def _whole(w):
    '''floor laid between the pieces until all hang together'''
    while True:
        left=set(w.floor); comp=[]
        while left:
            q=[left.pop()]; c=set(q)
            while q:
                x,y=q.pop()
                for v in V.values():
                    n=(x+v[0],y+v[1])
                    if n in left: left.discard(n); c.add(n); q.append(n)
            comp.append(c)
        if len(comp)==1: return
        A=max(comp,key=len); B=min((c for c in comp if c is not A),key=lambda c:min(abs(a[0]-b[0])+abs(a[1]-b[1]) for a in A for b in c))
        a,b=min(((a,b) for a in A for b in B),key=lambda t:abs(t[0][0]-t[1][0])+abs(t[0][1]-t[1][1]))
        x,y=a
        while (x,y)!=b:
            if x!=b[0]: x+=1 if b[0]>x else -1
            else: y+=1 if b[1]>y else -1
            w.floor.add((x,y))
def _solid(w):
    '''a platform will not take the tile that closes a ring round empty space: fill the holes'''
    X=[c[0] for c in w.floor]; Y=[c[1] for c in w.floor]; x0,x1,y0,y1=min(X)-1,max(X)+1,min(Y)-1,max(Y)+1; q=[(x0,y0)]; out={(x0,y0)}
    while q:
        x,y=q.pop()
        for v in V.values():
            n=(x+v[0],y+v[1])
            if x0<=n[0]<=x1 and y0<=n[1]<=y1 and n not in out and n not in w.floor: out.add(n); q.append(n)
    a={(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)}-out-w.floor; w.floor|=a; return len(a)
def _spans(w):
    '''nothing runs under empty space: floor over every underground pair'''
    P={e['t']:e['d'] for e in w.ents if e['n'] in ('pipe-to-ground','underground-belt')}
    for (x,y),d in P.items():
        v=V[(d+8)%16]
        for k in range(1,11):
            q=(x+v[0]*k,y+v[1]*k)
            if P.get(q)==(d+8)%16: w.floor|={(x+v[0]*i,y+v[1]*i) for i in range(k)}; break
Deck.whole=_whole; Deck.solid=_solid; Deck.roof=_spans
def station():
    """white science over Nauvis: three collectors, three crushers, one furnace and one assembler, all round the hub, which is the only store"""
    w=Deck(); CH=lambda k:f'{k}-asteroid-chunk'
    for x,k in ((-4,'metallic'),(1,'carbonic')): w.put('asteroid-collector',x,-8,N,**{'chunk-filter':[{'index':1,'name':CH(k)}]}); w.hand(x+1,-5,S,(CH(k),'<',4))
    w.put('asteroid-collector',5,-2,E,**{'chunk-filter':[{'index':1,'name':CH('oxide')}]}); w.hand(4,-1,W,(CH('oxide'),'<',4))
    for x,k,o in ((-4,'metallic','iron-ore'),(-2,'carbonic','carbon'),(1,'oxide','ice')):
        w.put('crusher',x,5,N,recipe=f'{k}-asteroid-crushing'); w.hand(x,4,S,(o,'<',200)); w.hand(x+1,4,N)
    w.put('electric-furnace',5,1); w.hand(4,1,E,('iron-plate','<',200),only='iron-ore'); w.hand(4,2,W)
    w.put('assembling-machine-2',-8,-4,recipe='space-science-pack'); w.hand(-5,-4,W); w.hand(-5,-3,E)
    for x,y in ((-5,4),(0,4),(4,0),(0,-5),(-5,-2),(0,8),(0,12),(7,12)): w.put(MPO,x,y)
    for x in (-3,0,3,6):
        for y in (9,13): w.put('solar-panel',x,y)
    w.floor|=box(-5,-5,4,4)|box(-1,5,0,8)|box(-1,12,1,12)|box(7,12,8,12); w.solid()
    return w
def ship():
    """flies to the next planet: guns all round the hub with a hand each, chunks in by two short belts, fuel, oxidizer and rounds made aboard"""
    w=Deck(); CH=lambda k:f'{k}-asteroid-chunk'; COL=lambda k:{'chunk-filter':[{'index':1,'name':CH(k)}]}; MAG='firearm-magazine'
    # bow: four guns the hub feeds itself
    for x in (-4,-2,0): w.put('gun-turret',x,-7,N); w.hand(x if x!=-2 else -1,-5,N,only=MAG,n='fast-inserter')
    # five more before them, off a belt of rounds
    w.hand(3,-5,N,only=MAG,n='fast-inserter'); w.b(3,-6,N,3); w.b(3,-9,W,9)
    for x in (-5,-3,-1,1,3): w.put('gun-turret',x,-12,N); w.hand(x,-10,N,n='fast-inserter')
    # chunks
    w.put('asteroid-collector',-9,-9,N,**COL('metallic')); w.hand(-8,-6,S,(CH('metallic'),'<',4))
    w.put('asteroid-collector',-12,-9,N,**COL('carbonic')); w.hand(-11,-6,S,(CH('carbonic'),'<',4))
    w.b(-11,-5,E,5); w.b(-6,-5,S,2); w.hand(-5,-4,E)
    w.put('asteroid-collector',6,-9,N,**COL('oxide')); w.hand(7,-6,S,(CH('oxide'),'<',4)); w.b(7,-5,W,2); w.b(5,-5,S,2); w.hand(4,-4,W)
    # port side: plates, rounds
    w.put('electric-furnace',-8,-3); w.hand(-5,-3,W,('iron-plate','<',400),only='iron-ore'); w.hand(-5,-2,E)
    w.put('assembling-machine-2',-8,0,recipe=MAG); w.hand(-5,0,W,(MAG,'<',1500)); w.hand(-5,1,E)
    # stern
    for x,k,o,n in ((-4,'metallic','iron-ore',400),(-2,'carbonic','carbon',200),(1,'oxide','ice',200)):
        w.put('crusher',x,5,N,recipe=f'{k}-asteroid-crushing'); w.hand(x,4,S,(o,'<',n)); w.hand(x+1,4,N)
    # starboard: water, fuel, oxidizer
    w.put('chemical-plant',5,-3,N,recipe='ice-melting'); w.hand(4,-2,E,only='ice'); w.fport(5,0,'water'); w.fport(7,0,'nowa')
    w.put('chemical-plant',5,2,N,recipe='thruster-fuel'); w.hand(4,2,E,only='carbon'); w.fport(5,1,'water'); w.fport(7,1,'nowb'); w.fport(5,5,'fuel'); w.fport(7,5,'nowc')
    w.hand(3,4,S,only='iron-ore'); w.b(3,5,S,5)
    w.put('chemical-plant',5,8,N,recipe='thruster-oxidizer'); w.hand(4,9,E); w.fport(5,7,'water'); w.fport(7,7,'nowd'); w.fport(5,11,'ox'); w.fport(7,11,'nowe')
    # flank guns, fed over a tile
    w.put('gun-turret',-9,3); w.hand(-6,3,W,only=MAG,n='long-handed-inserter')
    for x in (9,13):
        for y in (-4,-1,2,5): w.put('solar-panel',x,y)
    for x in (-16,-12):
        for y in (-3,0,3): w.put('solar-panel',x,y)
    T1,T2=(-6,13),(2,13)
    for x,y in (T1,T2): w.put('thruster',x,y,N); w.fport(x-1,y,'fuel'); w.fport(x+4,y,'ox'); w.fport(x+4,y+2,'fuel'); w.fport(x-1,y+2,'ox')
    w.strict=True; B=(-12,-4,16,16)
    w.pipe([(5,0),(5,1)],'water'); w.pipe([(5,1),(5,7)],'water',box=B)
    w.pipe([(5,11),(6,13)],'ox',box=B); w.pipe([(5,11),(-2,13)],'ox',box=B); w.pipe([(5,5),(1,13)],'fuel',box=B); w.pipe([(1,13),(-2,15)],'fuel',box=B)
    need=[e for e in w.ents if SIZE[e['n']][2] in ELECTRIC|{'asteroid-collector','solar-panel','furnace'}]
    w.reserved|=box(-13,-13,-6,-10)|box(5,-13,9,-10); w.poles(MPO,targets=need); w.roof(); w.whole(); print('holes',w.solid(),'floor',len(w.floor)); return w
def bill(w,have=()):
    from collections import Counter
    c=Counter(SIZE[e['n']][3] for e in w.ents); c['space-platform-foundation']=len(w.floor-set(have)); return c
class Orbit:
    """a platform, by its name"""
    def __init__(o,g,name): o.g=g; o.name=name
    P="local p for _,q in pairs(f.platforms) do if q.valid and q.name=='%s' then p=q end end local s=p and p.surface local h=p and p.hub "
    def lua(o,c): return o.g.lua(o.P%o.name+c)
    def js(o,c): return json.loads(o.lua(c))
    @property
    def surf(o): return o.lua('rcon.print(s.name)')
    def floor(o): return {tuple(map(int,q.split(','))) for q in o.lua("local o={} for _,t in pairs(s.find_tiles_filtered{name='space-platform-foundation'}) do o[#o+1]=t.position.x..','..t.position.y end rcon.print(table.concat(o,';'))").split(';') if q}
    def tiles(o,w):
        t=';'.join(f'{x},{y}' for x,y in sorted(w.floor-o.floor(),key=lambda c:max(abs(c[0]),abs(c[1]))))
        o.lua(f"for x,y in ('{t};'):gmatch('([^,;]+),([^,;]+);') do s.create_entity{{name='tile-ghost',inner_name='space-platform-foundation',position={{tonumber(x)+0.5,tonumber(y)+0.5}},force=f}} end")
    def build(o,w): 
        m=o.g.build(w.ents,o.surf); 
        return m
    def wire(o,w):
        """red wire from the hub to every hand that looks at it"""
        t=';'.join(f'{x},{y}' for x,y,_ in w.wired)
        return o.lua(f"local n=0 local hc=h.get_wire_connector(defines.wire_connector_id.circuit_red,true) for x,y in ('{t};'):gmatch('([^,;]+),([^,;]+);') do local q={{tonumber(x),tonumber(y)}} local e=s.find_entities_filtered{{position=q,type='inserter'}}[1] or s.find_entities_filtered{{position=q,ghost_type='inserter'}}[1] if e and hc.connect_to(e.get_wire_connector(defines.wire_connector_id.circuit_red,true)) then n=n+1 end end local b=h.get_or_create_control_behavior() b.read_contents=true rcon.print(n)")
    def hold(o): return dict(o.js("local o={} for _,q in pairs(h.get_inventory(defines.inventory.hub_main).get_contents()) do o[q.name]=(o[q.name] or 0)+q.count end rcon.print(helpers.table_to_json({c=o}))")['c'] or {})
if __name__=='__main__':
    sys.path.insert(0,'/tmp')
    from draw import show
    w=globals()[sys.argv[1]](); show(w,-20,-13,20,19); print(bill(w))
    for y in range(-13,19): print(y,''.join('#' if (x,y) in w.floor else '.' for x in range(-20,20)))
