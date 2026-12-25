"""Stage 37: crude is the tight supply (7 southern wells give about 33/s, 3 at home 6/s, a refinery wants 20/s).
Beacons with speed modules at the wells, productivity modules in refineries, crackers, plastic and the circuits after them."""
from s36_robot_road import *
from s28_more_trains import new_train, go_group
def boost_shop():
    """home pods: beacons at (60.5,3.5) and productivity modules at (48.5,9.5)"""
    print(also(57, 3, copper_cable=40, advanced_circuit=40), want(48, 12, advanced_circuit=30))
    return recipe(60.5, 3.5, "beacon", 60.5, 1.5, 4), recipe(48.5, 9.5, "productivity-module", 50.5, 9.5, 30)
def hands_of(x, y):
    """the hands that touch the machine at x,y"""
    return jl(f"R={{}} for _,e in pairs(S.find_entities_filtered{{type='inserter',position={{{x},{y}}},radius=4}}) do R[#R+1]={{e.position.x,e.position.y,e.pickup_position.x,e.pickup_position.y,e.drop_position.x,e.drop_position.y,e.status}} end")
def wells():
    return jl("R={} for _,e in pairs(S.find_entities_filtered{name='pumpjack',area={{150,220},{210,260}}}) do local o=e.mining_target R[#R+1]={e.position.x,e.position.y,math.floor(o.amount/3000)} end")
def beacon_spots(n=3, box=(162, 228, 198, 250)):
    """greedy: the free 3x3 places whose reach (3 tiles past the edge) covers most yield"""
    W = [tuple(v) for v in wells()]; free = jl(f"R={{}} for x={box[0]},{box[2]} do for y={box[1]},{box[3]} do if S.can_place_entity{{name='beacon',position={{x+.5,y+.5}},force=F,build_check_type=defines.build_check_type.manual}} then R[#R+1]={{x+.5,y+.5}} end end end")
    got, hits = [], {w: 0 for w in W}
    for _ in range(n):
        def worth(q): return sum(w[2]*.3/math.sqrt(1) * (1/ (1+hits[w])) for w in W if abs(w[0]-q[0]) <= 6 and abs(w[1]-q[1]) <= 6)
        F_ = [tuple(q) for q in free if all(abs(q[0]-g[0]) >= 3 or abs(q[1]-g[1]) >= 3 for g in got)]
        if not F_: break
        b = max(F_, key=worth); got.append(b)
        for w in W:
            if abs(w[0]-b[0]) <= 6 and abs(w[1]-b[1]) <= 6: hits[w] += 1
    return got, hits
def coal_first():
    """coal trains get into a full smelter before the ore trains: both iron smelters stood dark for ~40 minutes, their platforms always taken by ore"""
    return lua("local n=0 for _,t in pairs(game.train_manager.get_trains{}) do local s=t.get_schedule() if s.group=='Coal' or s.group=='Coal 2' then s.priority=100 n=n+1 end end P(n)")
def iron_coal():
    """a coal train of its own for the two iron smelters"""
    p = new_train("Coal 3", "coal", "Coal mine", "Fe smelter 2", c=-145); return p
def iron_coal_go():
    print(go_group("Coal 3", "coal"))
    return calls("Coal 3", [("Coal mine", "full", 120), ("Fe smelter 2", "empty", 60), ("Fe smelter", "empty", 60)], "Coal mine")
def rocket_cart(n=10, low=12):
    """as fuel_cart, but with rocket fuel: 10 pieces last as long as 250 coal"""
    L = [tuple(v) for v in hungry(low)]
    if not L: return 0
    stockup({"rocket-fuel": n*len(L)+2, "repair-pack": 50, "explosive-rocket": 600, "construction-robot": 20}, maxmin=1); x, y = pos()[:2]
    k = len(L)
    while L:
        b = min(L, key=lambda v: (v[0]-x)**2+(v[1]-y)**2); L.remove(b); x, y = b
        go((x+4, y))
        lua(f"for _,e in pairs(S.find_entities_filtered{{name='locomotive',position={{{x},{y}}},radius=30}}) do local i=e.get_fuel_inventory() if i.get_item_count('coal')<{low} and i.get_item_count('rocket-fuel')<3 then for _,q in pairs(S.find_entities_filtered{{name='item-request-proxy',position=e.position,radius=3}}) do q.destroy() end local slot for j=1,#i do if not slot and not i[j].valid_for_read then slot=j-1 end end if slot then S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='rocket-fuel'}},items={{in_inventory={{{{inventory=defines.inventory.fuel,stack=slot,count={n}}}}}}}}}}}}} end end end P(1)"); run(400)
    return k
def rocket_stop():
    """the fuel stop and the engines go over to rocket fuel (1500 lay unused); the iron smelter keeps its coal: robots had drained it for the engines"""
    print(lua("for _,q in pairs{{102.5,91.5},{107.5,91.5}} do local e=S.find_entities_filtered{type='logistic-container',position=q,radius=.4}[1] P(e and e.name, e and e.order_upgrade{target='iron-chest',force=F}) end"))
    print(lua("local k=0 local seen={} for _,t in pairs(game.train_manager.get_trains{}) do local s=t.get_schedule() if not seen[s.group] then seen[s.group]=true local L=s.get_interrupts() for _,i in pairs(L) do if i.name=='fuel' then i.conditions={{type='fuel_item_count_any',compare_type='and',condition={first_signal={type='item',name='coal'},constant=12,comparator='<'}},{type='fuel_item_count_any',compare_type='and',condition={first_signal={type='item',name='rocket-fuel'},constant=3,comparator='<'}}} k=k+1 end end s.set_interrupts(L) end end P('groups',k)"))
    chores()
def crude_home():
    """the west has 25,000 petroleum and 18,000 light oil in its tanks: all crude goes to the oil works for now"""
    return calls("Crude", [("Crude oil", "full", 120), ("Oil works", "empty", 60)])
def beacons(n=2):
    """beacons at the best places by the southern wells, two speed modules in each"""
    got, hits = beacon_spots(n); p = Plan("well beacons")
    for x, y in got: p.add("beacon", math.floor(x)-1, math.floor(y)-1)
    print(got, standing(p)); p.place(); stockup({"beacon": n, "speed-module": 2*n, "medium-electric-pole": 3, "repair-pack": 50, "explosive-rocket": 600, "construction-robot": 20}, maxmin=1)
    build((180, 243), stay=6)
    lua("for _,e in pairs(S.find_entities_filtered{name='beacon'}) do local i=e.get_module_inventory() if i.is_empty() then S.create_entity{name='item-request-proxy',position=e.position,force=F,target=e,modules={{id={name='speed-module'},items={in_inventory={{inventory=i.index,stack=0,count=1},{inventory=i.index,stack=1,count=1}}}}}} end end P(1)"); run(600)
    return jl("R={} for _,e in pairs(S.find_entities_filtered{name={'beacon','pumpjack'}}) do R[#R+1]={e.name,e.position.x,e.position.y,e.status,e.get_module_inventory().get_item_count(),e.type=='mining-drill' and e.speed_bonus or 0} end")
def circuit_rows(x, y, n=6):
    """n pairs of machines on 11x3 tiles each: copper chest > cable > circuits > provider chest, iron from a second requester; about 60 circuits a minute a pair"""
    p = Plan(f"circuits {x},{y}")
    for i in range(n):
        q = y+3*i
        p.chest(x, q, "requester-chest", req={"copper-plate": 100}); p.ins(x+1, q, E, "fast-inserter")
        p.add("assembling-machine-2", x+2, q, recipe="copper-cable"); p.ins(x+5, q, E, "fast-inserter"); p.ins(x+5, q+2, E, "fast-inserter")
        p.add("assembling-machine-2", x+6, q, recipe="electronic-circuit")
        p.chest(x+10, q, "requester-chest", req={"iron-plate": 100}); p.ins(x+9, q, W, "fast-inserter")
        p.ins(x+9, q+2, E, "fast-inserter", **K("electronic-circuit", 1500)); p.chest(x+10, q+2, "passive-provider-chest")
        poles(p, [(x+1, q+1), (x+5, q+1), (x+9, q+1)] if i % 2 == 0 else [])
    return p
def free_box(w, h, x0, y0, x1, y1, near, step=2):
    """places for a w x h block with nothing on it (trees do not count): nearest first"""
    L = jl(f"R={{}} for x={x0},{x1},{step} do for y={y0},{y1},{step} do local a={{{{x,y}},{{x+{w},y+{h}}}}} if S.count_entities_filtered{{area=a,force=F}}==0 and S.count_entities_filtered{{area=a,type={{'cliff'}}}}==0 and S.count_tiles_filtered{{area=a,collision_mask='water_tile'}}==0 then R[#R+1]={{x,y}} end end end")
    return sorted([tuple(v) for v in L], key=lambda q: math.hypot(q[0]-near[0], q[1]-near[1]))[:8]
def west_rows(rows=(8, 9, 10, 11)):
    """four more boilers on the west side of the coal belt (7.2 MW): the lasers, guns and poles there move aside first"""
    lua("for _,e in pairs(S.find_entities_filtered{force=F,area={{389,-178},{402,-166.1}},type={'electric-turret','ammo-turret','electric-pole'}}) do if e.position.x>390 and e.position.x<402 and not (e.position.x<392 and e.position.y<-175.9) then e.order_deconstruction(F) end end P(1)")
    p = Plan("west rows")
    for r in rows:
        y = -202+3*r; p.ins(401, y+1, W, "fast-inserter"); p.add("boiler", 399, y, W); p.add("steam-engine", 394, y, W); p.add("steam-engine", 389, y, W)
    poles(p, [(401, -178), (401, -173), (401, -170), (388, -174), (388, -170)]); return p
def reask(x, y, **items):
    """the requester chest on tile x,y asks for exactly these items from now on"""
    t = "{"+",".join(f"['{k.replace('_', '-')}']={v}" for k, v in items.items())+"}"
    return lua(f"local T={t} local e=S.find_entities_filtered{{name='requester-chest',position={{{x+.5},{y+.5}}},radius=.6}}[1] local c=e.get_logistic_sections().get_section(1) for i=c.filters_count,1,-1 do c.clear_slot(i) end local i=0 for n,k in pairs(T) do i=i+1 c.set_slot(i,{{value={{type='item',name=n,quality='normal',comparator='='}},min=k}}) end P('asks',c.filters_count)")
def frame_pod_to_circuits():
    """the four frame makers at (214,66) stood still for want of electric engines: two make cable now, two circuits, about 120 a minute for the robots"""
    print(reask(214, 66, copper_plate=200, iron_plate=100, copper_cable=300))
    H = {(214.5, 63.5): "copper-cable", (211.5, 66.5): "copper-cable", (214.5, 69.5): "electronic-circuit", (217.5, 66.5): "electronic-circuit"}
    out = []
    for (x, y), r in H.items():
        h = [q for q in hands_of(x, y) if abs(q[2]-x) <= 1.5 and abs(q[3]-y) <= 1.5 and max(abs(q[4]-x), abs(q[5]-y)) > 1.6]
        out.append((r, h)); recipe(x, y, r, h[0][0], h[0][1], 600)
    return out
def pack_taps():
    """red, green and blue packs for the nine first labs at home: hands off the science belts into storage chests that robots draw on"""
    p = Plan("pack taps"); k = lambda i: {**fl(i), **K(i, 150)}
    p.ins(186, -25, S, "fast-inserter", **k("automation-science-pack")); p.chest(186, -24, "storage-chest")
    p.ins(172, -25, S, "fast-inserter", **k("logistic-science-pack")); p.chest(172, -24, "storage-chest")
    p.ins(200, -42, N, "fast-inserter", **k("chemical-science-pack")); p.chest(200, -43, "storage-chest")
    poles(p, [(173, -25), (201, -42)]); return p
def oil_lasers():
    """a ring of lasers round the oil field: razed twice (minutes ~2320 and ~2500), each time from the south"""
    Q = [(172, 251), (176, 251), (186, 250), (191, 247), (196, 243), (197, 236), (197, 230), (165, 241), (164, 247), (170, 231), (183, 228), (190, 250), (168, 254)]
    ok = [q for q in Q if not standing(laser_posts([q], "t"))]; p = laser_posts(ok, "oil lasers"); p.place(); return ok
def fill_beacons(box, mod="speed-module"):
    return lua(f"local n=0 for _,e in pairs(S.find_entities_filtered{{name='beacon',area={{{{{box[0]},{box[1]}}},{{{box[2]},{box[3]}}}}}}}) do local i=e.get_module_inventory() if i.is_empty() then S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='{mod}'}},items={{in_inventory={{{{inventory=i.index,stack=0,count=1}},{{inventory=i.index,stack=1,count=1}}}}}}}}}}}} n=n+1 end end P('beacons asking',n)")
def frames():
    """robot frames hold yellow science back, and batteries hold the frames back: four beacons at the battery maker, a new pod for frames at (188,70)"""
    p = Plan("battery beacons")
    for x, y in ((42, -17), (45, -17), (39, -18), (42, -8)): p.add("beacon", x-1, y-1)
    poles(p, [(44, -20), (44, -8)]); print(standing(p)); p.place()
    q = fast_pod(188, 70, {k: ("flying-robot-frame", 60) for k in "NESW"}); q.name = "frame pod 2"
    for e in q.ents:
        if e["name"] == "passive-provider-chest": e["name"] = "storage-chest"
    print(standing(q)); q.place()
    return recipe(30.5, 18.5, "laser-turret", 32.5, 18.5, 20)
def store_pod(cx, cy, mach, extra=None, name="store pod"):
    """fast_pod with storage chests for its goods (they need no advanced circuits)"""
    q = fast_pod(cx, cy, mach, extra); q.name = f"{name} {cx},{cy}"
    for e in q.ents:
        if e["name"] == "passive-provider-chest": e["name"] = "storage-chest"
    return q
def red_pods(a=(224, 68), b=(180, 64)):
    """advanced circuits for the robots' shops, so that the blue works keep all of theirs: one pod of four makers, one of cable and circuits"""
    P1 = fast_pod(*a, {k: ("advanced-circuit", 300) for k in "NESW"}, {"copper-cable": 160, "electronic-circuit": 60, "plastic-bar": 60})
    P2 = fast_pod(*b, {"N": ("copper-cable", 800), "W": ("copper-cable", 800), "E": ("copper-cable", 800), "S": ("electronic-circuit", 600)}, {"copper-plate": 300, "copper-cable": 200, "iron-plate": 60})
    return P1, P2
def both_lanes():
    """the plant's belt had a full left lane and a thin right one: half the row at y -154 now dives under the belt and joins from the east"""
    lua("for _,e in pairs(S.find_entities_filtered{type='transport-belt',area={{399,-154},{400,-153}}}) do e.order_deconstruction(F) end P(1)")
    p = Plan("both lanes"); p.add("splitter", 399, -154, E); p.belt([(400, -154), (401, -154)]) if False else None
    p.add("transport-belt", 400, -153, E); p.ug(401, -153, 404, -153); p.belt([(405, -153), (405, -152), (403, -152)]); return p
