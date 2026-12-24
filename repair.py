"""Order again whatever of the drawing does not stand (after losses or a refused ghost). Usage: repair.py STAGES_FUNCTION_COUNT"""
import base; from base import *; from bench import *
def mend(g,shop=None,say=True):
    m=set(g.check(w.ents,real=True)); es=[e for e in w.ents if f"{e['n']}@{e['x']},{e['y']}" in m]
    if es:
        if say: g.say('mending',Counter(e['n'] for e in es))
        for e in es:
            if e['n'].endswith('splitter'):
                for c in w.tiles(e['n'],*e['t'],e['d']): g.lua(f"for _,e in pairs(s.find_entities_filtered{{position={{{c[0]}+0.5,{c[1]}+0.5}},type='transport-belt'}}) do e.order_deconstruction(f) end")
        g.run(60)
        if shop: 
            k,_=lacking(g,es)
            if k: shop.make(k)
        g.build(es); g.wait(300)
    return len(es)
def everything():
    drawn()
    for f in STAGES: f()
if __name__=='__main__':
    g=Game(ROOT+'/.game/main'); everything(); mend(g,Shop(g,BENCH[:7])); print(g.ghosts(),g.check(w.ents,real=True)[:20])
