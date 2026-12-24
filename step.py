"""City building steps in the real game.  python challenge/step.py yard | ports | block i j | trains | check"""
from city import *; from g import *
PARKING = 1      # 1 once the depots are built and every train can reach one
FAR = [(2, 2), (2, 0), (0, 0), (4, 4), (4, 3)]      # blocks whose far quarter needs a fourth port
PHASE = [c for c in phase() if __import__("os").environ.get("SOUTH_ONLY") is None or c[1] >= 0]; CITY_SEGS = segs() if __import__("os").environ.get("SOUTH_ONLY") is None else box_segs(0, 0, *BOX)
def yard(g, cells=PHASE, streets=None):
    Y, B = make(cells, streets or CITY_SEGS); L = Y.out(); print('yard', L.clash[:4], L.bill()); print(L.paste(g)); return L
def ports(g, cells=PHASE):
    """a roboport on (or by) every pad of the blocks; those that stand stay"""
    L = Layout(); P, C = stands(g); have_ = [tuple(map(float, l.split(','))) for l in g.lua("for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player'}) do if e.name=='roboport' or e.name=='entity-ghost' and e.ghost_name=='roboport' then rcon.print(e.position.x..','..e.position.y) end end").split() if l]
    import math; ROAD = make(PHASE, CITY_SEGS)[0].out().occ      # no port on a street, built or not
    for c in cells:
        b = PLAN[c][1](*c) if c in PLAN else Block(*c)
        for px, py in PADS + [(58, 61)]*(c in FAR):
            X, Y = b.c(px, py)
            if any(math.dist((X+2, Y+2), h) < 14 for h in have_): continue
            ok = [(x, y) for x in range(X-12, X+13) for y in range(Y-12, Y+13) if all((x+i, y+j) not in C and (x+i, y+j) not in ROAD and (b.L.occ.get((x+i, y+j)) or 'roboport') == 'roboport' for i in range(4) for j in range(4))]
            if not ok: print('no room', c, px, py); continue
            q = min(ok, key=lambda o: math.dist(o, (X, Y))); L.at('roboport', *q, 4, 4); print(c, 'port at', q)
    if L.ents: lay(g, L)
def blocks(g, *cells):
    for c in cells:
        b = PLAN[c][1](*c); stops(c, b); M = Layout(); num = {}
        for e in b.L.ents:
            if e['name'] != 'roboport': M.ents.append(e); num[e['entity_number']] = len(M.ents); e['entity_number'] = len(M.ents)
        M.occ = {k: v for k, v in b.L.occ.items() if v != 'roboport'}
        M.wires = [[num[p], q, num[r], t] for p, q, r, t in b.L.wires]; print(c, PLAN[c][0]); evict(g, M); lay(g, M)
def restop(g, *cells):
    """only the chests and stops of standing blocks, laid over them: names, limits, the counting wires"""
    for c in cells:
        b = PLAN[c][1](*c); stops(c, b); M = Layout(); num = {}
        for e in b.L.ents:
            if 'chest' in e['name'] or e['name'] == 'train-stop': M.ents.append(e); num[e['entity_number']] = len(M.ents); e['entity_number'] = len(M.ents)
        M.wires = [[num[p], q, num[r], t] for p, q, r, t in b.L.wires]; print(c, M.paste(g))
def reline(g):
    """every line's schedule written afresh from line()"""
    for n in sorted(set(filter(None, g.lua("for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do rcon.print(t.group or '') end").split('\n')))): print(n, regroup(g, n, n))
def regroup(g, old, new):
    """the trains of one line put on another line's schedule"""
    import json
    rec = [dict(station=s, wait_conditions=w) for s, w in line(new)]
    from trains import FUEL, PARK
    return g.lua(f"""local n=0 for _,t in pairs(game.train_manager.get_trains{{surface='nauvis'}}) do if t.group=='{old}' then local s=t.get_schedule() s.group='{new}' if #(s.get_records() or {{}})==0 or n==0 then s.set_records(helpers.json_to_table([==[{json.dumps(rec)}]==])) s.set_interrupts(helpers.json_to_table([==[{json.dumps([FUEL] + [PARK]*PARKING)}]==])) end n=n+1 end end for _,t in pairs(game.train_manager.get_trains{{surface='nauvis'}}) do if t.group=='{new}' then t.manual_mode=true t.manual_mode=false end end rcon.print('regrouped '..n)""").strip()
def settle(g, rounds=3, m=3):
    for i in range(rounds):
        run(g, m); n = ghosts(g)
        print(f'{n} ghosts still', len(dark(g)), 'dark |', autowire(g), '|', feed(g)) if n > 80 else print(bridge(g), '|', light(g), '|', ghosts(g))      # poles are only added once nearly all stands
def trains(g, *plan):
    """plan: (stand cell, side, stops, group, filters): a train set on the rails at that block side's platform"""
    from trains import train
    for c, side, stops, group, *f in plan:
        it = group.split('+'); it = [{'coal2': 'coal'}.get(q, q) for q in it]
        if not f or not f[0]: f = [it*2 if len(it) == 1 else it]      # every wagon is locked to its item: no hand can fill it with another
        k, a, b, sd = block(*c)[side]; L, xt = train(Seg(k, a, b), sd, stops, group, *f); print(group, L.paste(g, **xt))
def line(it):
    """there and back: L it, U it; two things 'a+b': front wagon a, rear wagon b, each loaded where it is made"""
    from trains import full, EMPTY, loaded
    if it == 'iron store': return [('L iron-plate', full('iron-plate')), ('U iron-plate+copper-plate', EMPTY)]
    if it == 'coal2': return [('Fuel', full('coal')), ('U coal', EMPTY)]      # the fuel stop's platform is the coal mine's second one
    p = it.split('+')
    if len(p) == 1 or ('L '+it) in ONE: return [('L '+it, full(p[0], 100 if 'pack' in it else 400)), ('U '+it, EMPTY)]
    return [('L '+p[0], loaded(p[0], some(p[0]))), ('L '+p[1], loaded(p[1], some(p[1]))), ('U '+it, EMPTY)]
ONE = {'L automation-science-pack+logistic-science-pack', 'L stone+stone-brick'}; MIX = {'electronic-circuit': 300, 'steel-plate': 1500, 'iron-plate': 1000, 'copper-plate': 800, 'plastic-bar': 3500, 'advanced-circuit': 400, 'sulfur': 1000, 'stone': 1500, 'stone-brick': 1500}
def some(it): return MIX.get(it, 38*STACK.get(it, 100))
def drive(g): return g.lua("local n=0 for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do if t.manual_mode and #t.carriages==3 then t.manual_mode=false n=n+1 end end rcon.print('driving '..n)")
def unjam(g):
    """a train set down on a platform does not count as arrived; if another holds the stop's one place, it is sent on by its schedule"""
    return g.lua("""local s=game.surfaces.nauvis for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do if t.state==defines.train_state.destination_full and t.schedule then local l=t.front_stock local c=t.schedule.current local nm=t.schedule.records[c].station
 for _,e in pairs(s.find_entities_filtered{name='train-stop',position=l.position,radius=6}) do if e.backer_name==nm and math.abs(e.position.x-l.position.x)+math.abs(e.position.y-l.position.y)<=5.5 and e.get_train_stop_trains then local nx=c%#t.schedule.records+1 t.go_to_station(nx) rcon.print('sent on '..(t.group or '')..' to '..t.schedule.records[nx].station) end end end end""").strip()
def wrecks(g):
    """a train that lost a part in a raid blocks its street: it is taken up"""
    return g.lua("""local o='' for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do if #t.carriages~=3 then local gh=0 for _,e in pairs(t.carriages) do gh=gh+#game.surfaces.nauvis.find_entities_filtered{type='entity-ghost',ghost_type={'locomotive','cargo-wagon'},position=e.position,radius=18} end if gh==0 then for _,e in pairs(t.carriages) do e.order_deconstruction('player') end o=o..(t.group or '?')..' '..math.floor(t.carriages[1].position.x)..','..math.floor(t.carriages[1].position.y)..'; ' end end end rcon.print('wrecks '..o)""").strip()
def refuel(g):
    """a locomotive almost out of coal gets some by robot (it would hold the fuel stop's one place and never arrive)"""
    return g.lua("""local n=0 for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do for _,l in pairs(t.locomotives.front_movers) do if l.get_fuel_inventory().get_item_count()<12 and #l.surface.find_entities_filtered{name='item-request-proxy',position=l.position,radius=3}==0 then
 l.surface.create_entity{name='item-request-proxy',position=l.position,force='player',target=l,modules={{id={name='coal'},items={in_inventory={{inventory=defines.inventory.fuel,stack=0,count=50}}}}}} n=n+1 end end end rcon.print('refuel orders '..n)""").strip()
def tstat(g):
    return g.lua("""local N={} for k,v in pairs(defines.train_state) do N[v]=k end for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do local l=t.front_stock local s=t.schedule local c={} for _,i in pairs(t.get_contents()) do c[#c+1]=i.name..'='..i.count end
 local f=0 for _,x in pairs(t.locomotives.front_movers) do f=f+x.get_fuel_inventory().get_item_count() end rcon.print((t.group or '')..' '..math.floor(l.position.x)..','..math.floor(l.position.y)..' '..(t.manual_mode and 'MANUAL ' or '')..N[t.state]..' -> '..(s and s.records[s.current].station or 'none')..' fuel '..f..' '..table.concat(c,' ')) end""")
def ghosted(g): return g.lua("for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='entity-ghost',limit=40}) do rcon.print(e.ghost_name..' '..e.position.x..','..e.position.y) end")
if __name__ == '__main__':
    g = main(); c, a = sys.argv[1], sys.argv[2:]
    if c == 'yard': yard(g)
    elif c == 'ports': n = list(map(int, a)); ports(g, list(zip(n[::2], n[1::2])) or PHASE)
    elif c == 'block': n = list(map(int, a)); blocks(g, *zip(n[::2], n[1::2])); settle(g, 2)
    elif c == 'repair': yard(g); blocks(g, *[q for q in sorted(PLAN) if q in PHASE])      # everything drawn is laid again: what stands stays, what is lost without a ghost comes back
    elif c == 'restop': n = list(map(int, a)); restop(g, *zip(n[::2], n[1::2]))
    elif c == 'reline': reline(g)
    elif c == 'regroup': print(regroup(g, *a))
    elif c == 'settle': settle(g, int(a[0]), float(a[1]))
    elif c == "tstat": guard(g); drive(g); print(wrecks(g), refuel(g)); print(unjam(g)); print(tstat(g))
    elif c == 'ghosted': print(ghosted(g))
    elif c == 'go':        # go GROUP i j SIDE ...: one more train of a line of LINES, set down at that platform
        for k in range(0, len(a), 4): trains(g, ((int(a[k+1]), int(a[k+2])), a[k+3], line(a[k]), a[k], a[k].split('+') if '+' in a[k] else None))
    elif c == 'railcheck':       # what of the yard's rails and signals does not stand
        import json
        Y, B = make(PHASE, CITY_SEGS); L = Y.out()
        S = set(g.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type={'straight-rail','curved-rail-a','curved-rail-b','half-diagonal-rail','rail-signal','rail-chain-signal','train-stop'}}) do o[#o+1]=e.name..' '..e.position.x..' '..e.position.y end rcon.print(table.concat(o,'\\n'))").split('\n'))
        S2 = {(n, float(x), float(y)) for n, x, y in (l.split() for l in S if l)}
        M = [(e['name'], e['position']['x'], e['position']['y']) for e in L.ents if 'pole' not in e['name']]
        near = lambda m: any((m[0], m[1]+a, m[2]+b) in S2 for a in (-1, -.5, 0, .5, 1) for b in (-1, -.5, 0, .5, 1))
        print('stand', len(S2), 'drawn', len(M), 'missing', (lambda Q: (len(Q), [m for m in Q if m[2] < 280][:60]))([m for m in M if not near(m)]))
