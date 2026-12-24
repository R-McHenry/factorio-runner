# from b47: the slim Magpie (seven panels): floor, machines, plates for rounds, packed by weight, a rocket after another
LIB3=True; exec(open('boot45.py').read())
s_=open('boot35.py').read(); exec(s_[s_.index("KEYS="):s_.index("patch(); info")]); exec(s_[s_.index("def feed"):s_.index("if g.lua(f\"local n=0")])
W=ship((9,-12)); o=Orbit(g,SH); ALL=bill(W.ents); FL='space-platform-foundation'
WT=dict(g.js("local o={} for _,n in pairs{"+','.join(f"'{k}'" for k in list(ALL)+[FL,'iron-plate','firearm-magazine'])+"} do o[n]=prototypes.item[n].weight end rcon.print(helpers.table_to_json(o))"))
def need():
    have=Counter(dict(o.js("local o={} for _,e in pairs(s.find_entities_filtered{force=f}) do o[e.name]=(o[e.name] or 0)+1 end rcon.print(helpers.table_to_json({c=o}))")['c'] or {})); h=o.hold()
    n={k:v-have.get(k,0)-h.get(k,0) for k,v in ALL.items() if k!=FL}; n[FL]=len(W.floor-o.floor())-h.get(FL,0)
    return {k:v for k,v in n.items() if v>0}
ORDER=[FL,'thruster','asteroid-collector','crusher','chemical-plant']
def loads(n):
    """the next rocket: what stands first in the order and still fits"""
    left=1e6; c={}
    for k in ORDER+[k for k in n if k not in ORDER]:
        m=min(n.get(k,0),int(left//WT[k]))
        if m>0 and len(c)<9: c[k]=m; left-=m*WT[k]
    return c
if __name__=='__main__' and not globals().get('LIB4'):
    g.lua("for _,e in pairs(s.find_entities_filtered{name='chemical-plant',force=f}) do local r=e.get_recipe() if r and r.name=='plastic-bar' then e.order_deconstruction(f) end end local e=s.find_entities_filtered{name='splitter',position={60.5,51}}[1] e.splitter_output_priority='left' local e=s.find_entity('inserter',{27.5,-48.5}) if e then e.order_deconstruction(f) end for _,p in pairs(s.find_entities_filtered{type='item-request-proxy',area={{0,-8},{14,6}}}) do p.destroy() end")
    shop.fetch({'processing-unit':700,'low-density-structure':700,'steel-plate':1500}); patch(); g.say(isle_wires(g)); k=0
    n=need(); g.say('wanted aboard',n)
    shop.make({'electric-engine-unit':64},idle=stoke,limit=600); info('engines',g.stock().get('electric-engine-unit')); g.save('b48p')
    while True:
        n=need()
        if not n: break
        c=loads(n); g.say('next',c); shop.make({**c,'piercing-rounds-magazine':100,'firearm-magazine':200},idle=stoke,limit=500)
        S=g.stock(); c={i:min(m,S.get(i,0)) for i,m in c.items() if S.get(i,0)>0}
        if sum(m*WT[i] for i,m in c.items())<1e5: g.say('nothing to send',c); patch(); continue
        rocket(c); o.build(W); o.wire(W); k+=1; g.say('left',need()); patch(); g.save('b48'+'abcdef'[k%6])
    g.save('b48')
