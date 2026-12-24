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
    w.floor|=box(-5,-5,4,4)|box(-1,5,0,8)|box(-1,12,1,12)|box(7,12,8,12)
    return w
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
    w=station(); show(w,-10,-10,16,17); print(bill(w))
