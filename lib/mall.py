"""The seed's workshops worked from one list: every machine takes the next thing that is short, its requester chest asks for what it needs.
python challenge/lib/mall.py MINUTES item=n ...      (the list is kept in challenge/mall.json)"""
from cluster import *; from g import *; import sys, json, time
CITY = [(178, 54), (190, 54)]      # s38.py: the workshops stand in the city, by the rail-fed stores; the other groups' requester chests went to the forward depots and the yellow block
around = lambda x, y: [(x+3, y), (x, y-3), (x-3, y), (x, y+3)]
SHOPS = {c: around(*c) for c in CITY}
FIXED = {(166, 54): {'iron-plate': 200, 'copper-plate': 60, 'steel-plate': 120, 'iron-gear-wheel': 80, 'pipe': 80, 'engine-unit': 15},
         (202, 54): {'firearm-magazine': 100, 'copper-plate': 300, 'steel-plate': 100, 'iron-plate': 200}}   # the second is the magazine works (it made red belts for a while: iron-gear-wheel 600, transport-belt 200, iron-plate 600); what the machines that never change need
RUN = {(169, 54): ('engine-unit', 300), (166, 51): ('iron-gear-wheel', 2500), (163, 54): ('copper-cable', 1500), (166, 57): ('flamethrower-turret', 80)}
RUN.update({(202, 57): ('firearm-magazine', 1500), (205, 54): ('piercing-rounds-magazine', 6000), (202, 51): ('piercing-rounds-magazine', 6000), (199, 54): ('piercing-rounds-magazine', 6000)})
SHOPS[(166, 54)] = []; SHOPS[(202, 54)] = []
F = 'challenge/mall.json'
def recipes(g, items):
    return json.loads(g.lua("local o={} for _,n in ipairs{%s} do local r=game.forces.player.recipes[n] local t={} for _,i in pairs(r.ingredients) do t[i.name]=i.amount end o[n]={ing=t,out=r.products[1].amount,ok=r.enabled,t=r.energy} end rcon.print(helpers.table_to_json(o))" % ','.join(f"'{i}'" for i in items)))
def request(g, chest, d):
    t = ','.join("{'%s',%d}" % kv for kv in d.items())
    return g.lua(f"""local e=game.surfaces.nauvis.find_entities_filtered{{position={{{chest[0]}+.5,{chest[1]}+.5}},name='requester-chest'}}[1] local p=e.get_requester_point() p.trash_not_requested=true local s=p.get_section(1) for i=1,s.filters_count do s.clear_slot(i) end
for i,r in ipairs{{{t}}} do s.set_slot(i,{{value={{type='item',name=r[1],quality='normal',comparator='='}},min=r[2]}}) end""")
def contents(g): return json.loads(g.lua("local T={} for _,n in pairs(game.forces.player.logistic_networks.nauvis or {}) do for _,c in pairs(n.get_contents()) do T[c.name]=(T[c.name] or 0)+c.count end end rcon.print(helpers.table_to_json(T))"))
def mall(g, want, minutes, step=3, hook=None):
    R = recipes(g, want); now = {}; end = g.tick() + minutes*3600; idle = 0
    for (x, y), (r, n) in RUN.items(): recipe(g, x, y, r, n)
    while True:
        S = contents(g); lack = [k for k in want if S.get(k, 0) < want[k] and R[k]['ok']]
        if not lack and all(v is None for v in now.values()): print('all there'); break
        changed = set()
        for chest, ms in SHOPS.items():
            for m in ms:
                k = now.get(m)
                if k and S.get(k, 0) < want[k] and (all(S.get(i, 0) >= a for i, a in R[k]['ing'].items()) or m not in now): continue
                busy = [v for v in now.values() if v]
                c = [q for q in lack if all(S.get(i, 0) >= 3*a for i, a in R[q]['ing'].items())]
                c = sorted(c, key=lambda q: (busy.count(q), S.get(q, 0)/want[q]))
                c = [q for q in c if busy.count(q) < (1 if (want[q]-S.get(q, 0))*R[q]['t']/R[q]['out'] < 60 else 3 if len(want) > 4 else 12)]
                n = c[0] if c else k if k and k in lack else None
                if n != k or m not in now:
                    now[m] = n; changed.add(chest)
                    if n: recipe(g, *m, n, want[n]+R[n]['out'])
        for chest in changed | ({(166, 54), (202, 54)} if idle == 0 else set()):
            d = dict(FIXED.get(chest, {}))
            for m in SHOPS[chest]:
                if now.get(m):
                    r = R[now[m]]; f = 90 if 'fast-transport' in now[m] else max(8, min(24, int(60/r['t']))) if max(r['ing'].values()) < 100 else 2
                    for i, a in r['ing'].items(): d[i] = d.get(i, 0) + a*f
            request(g, chest, d)
        idle = 1
        if g.tick() >= end: break
        if hook: hook()
        run(g, step)
    guard(g); S = contents(g); print('short:', {k: f'{S.get(k, 0)}/{v}' for k, v in want.items() if S.get(k, 0) < v}); print({k: S.get(k, 0) for k in ('iron-plate', 'copper-plate', 'steel-plate', 'iron-gear-wheel', 'copper-cable', 'iron-stick', 'electronic-circuit', 'advanced-circuit', 'engine-unit', 'stone', 'stone-brick')})
if __name__ == '__main__':
    g = main(); W = json.load(open(F)) if os.path.exists(F) else {}
    only = [a[5:].split(',') for a in sys.argv[2:] if a.startswith('only=')]
    for a in sys.argv[2:]:
        k, n = a.split('=')
        if k != 'only': W[k] = int(n)
    json.dump(W, open(F, 'w'), indent=0); t = time.time()
    if only: W = {k: v for k, v in W.items() if k in only[0]}
    mall(g, W, float(sys.argv[1]), hook=lambda: queue(g)); print(round(time.time()-t), 's')
    from drain import drain; print(drain(g)); print(stock(g))
