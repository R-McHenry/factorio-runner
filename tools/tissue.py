"""One genome, many tissues. On the standard map, free bench: python tissue.py [MINUTES]

A cell (step 48) is a roboport, its arms of poles and a head of brains; three plots of 21 by 16 lie open in it. What a plot
becomes is not written down: four deciders look at the stock and name what is short (page 2 iron furnaces, 3 copper furnaces,
4 steel, 5 another mall, 18 laboratories when nothing is short), and a plot without ore and without water takes it. Beside each arm an eye looks for ore and
plants the first mining tile, which floods the patch (flood.py). Long red wire, pole to pole: the genome, the stock (put
there by the first port alone) and signal-L, "somebody is building". Vitamins as in replicator.py.
"""
import json, math, os, sys
from cells import *
from organs import bench, stock_below
import flood
from replicator import smelt, P
M = "medium-electric-pole"
PAGES = ["port", "iron", "copper", "steel", "mall", "ore e", "ore s", "ore w", "ore n", "find e", "find s", "find w", "find n", "find e2", "find s2", "find w2", "find n2"]
PLOTS = dict(ne=(2, -16), se=(2, 6), sw=(-22, 6))
NEEDS = {"iron-ore": 4000, "copper-ore": 6000, "coal": 1000, "stone": 600}     # an ore is dug for only while less than this lies in stock
SOCKET = (10, -1)          # a pole of the cell, seen from each plot's corner
SITES = dict(e=(13, 1, (16, 0)), s=(1, 13, (0, 16)), w=(-19, 1, (-16, 0)), n=(1, -19, (0, -16)),
             e2=(13, -9, (16, 0)), s2=(-7, 13, (0, 16)), w2=(-19, -9, (-16, 0)), n2=(-14, -23, (-6, -21)))   # both sides of each arm, for an arm cuts a patch in two
SIDES = dict(e=(P, 0), s=(0, P), w=(-P, 0), n=(0, -P))
I, C_, G_, X, K, ST, T = "iron-plate", "copper-plate", "iron-gear-wheel", "electronic-circuit", "copper-cable", "steel-plate", "iron-stick"


def join(c, roots):
    ps = {k: (e["x"], e["y"]) for k, e in c.ents.items() if e["name"] == M}
    done = set(roots)
    while len(done) < len(ps):
        r, a, b = min((math.dist(ps[a], ps[b]), a, b) for a in ps if a not in done for b in done)
        assert r <= 9, (a, b, r)
        c.copper(a, b), done.add(a)


def furnaces(ore, out, limit, units=6):
    c = Cell()
    for i in range(units):
        smelt(c, f"f{i}", 7 * (i % 3), 4 * (i // 3), ore, out, limit)
    c.add("before", M, *SOCKET)
    join(c, ["before"])
    return c


def mall(want):
    c = Cell()
    w = lambda n: want.get(n, 1)
    jobs = [({I: 40}, G_, 200), ({I: 20, G_: 20}, "transport-belt", 100), *[({C_: 40}, K, 500)] * 4, ({I: 20, K: 60}, X, 300), ({I: 20, K: 60}, X, 300), ({I: 20, K: 60}, X, 300),
            ({G_: 20, X: 20, "transport-belt": 8}, "lab", w("lab")), ({"stone": 30}, "stone-furnace", w("stone-furnace")), ({I: 20}, T, 100), ({ST: 10, T: 20, K: 10}, M, w(M)),
            ({I: 20, G_: 20, X: 20}, "inserter", w("inserter")), ({I: 30, G_: 20, X: 10}, "assembling-machine-1", w("assembling-machine-1")),
            ({I: 30, G_: 20, X: 10}, "electric-mining-drill", w("electric-mining-drill")), ({I: 20, G_: 10, X: 20}, "blueprint-deployer", w("blueprint-deployer")),
            ({X: 20, K: 20}, "constant-combinator", w("constant-combinator")), ({X: 20, K: 20}, "decider-combinator", w("decider-combinator")),
            ({X: 20, K: 20}, "area-scanner", w("area-scanner"))]
    for i, (need, rec, lim) in enumerate(jobs):
        c.merge(bench({}, need, rec, hand=True, bar=4, limit=(rec, lim)), 5 * (i % 4), 3 * (i // 4), f"m{i}_")
    for e in c.ents.values():
        if e["name"] == "fast-inserter":
            e["name"] = "inserter"
    c.add("before", M, *SOCKET)
    join(c, ["before"])
    return c


RED_, GREEN_ = "automation-science-pack", "logistic-science-pack"


def science():
    """twelve labs, each with its own requester, and the benches that make their packs"""
    c = Cell()
    jobs = [({I: 40}, G_, 200), ({I: 40}, G_, 200)] + [({C_: 10, G_: 10}, RED_, 100)] * 3 + [({"inserter": 6, "transport-belt": 6}, GREEN_, 100)] * 3
    for i in range(20):
        x, y = 5 * (i % 4), 3 * (i // 4)
        if i < len(jobs):
            need, rec, lim = jobs[i]
            b = bench({}, need, rec, hand=True, bar=4, limit=(rec, lim))
        else:
            b = Cell()
            b.add("rq", "requester-chest", 0, 0, request_filters={"sections": [{"index": 1, "filters": [
                {"index": k + 1, "name": n, "quality": "normal", "comparator": "=", "count": 6} for k, n in enumerate((RED_, GREEN_))]}]})
            b.add("in", "inserter", 1, 0, W), b.add("lab", "lab", 2, 0), b.add("pole", M, 1, 1)
        c.merge(b, x, y, f"m{i}_")
    for e in c.ents.values():
        if e["name"] == "fast-inserter":
            e["name"] = "inserter"
    c.add("before", M, *SOCKET)
    join(c, ["before"])
    return c


def count_from(kw, green=True):
    kw["control_behavior"]["decider_conditions"]["outputs"][0]["networks"] = {"red": not green, "green": green}
    return kw


def port(bills):
    c = Cell()
    c.add("mid", M, 0, 0)
    c.add("port", "roboport", 1, 1, items=[{"id": {"name": "logistic-robot"}, "items": {"in_inventory": [{"inventory": 1, "stack": 6, "count": 50}]}}])   # its own carriers
    for k, (sx, sy) in SIDES.items():
        last = "mid"
        for r in (8, 16, 24):
            p = c.add(f"p{k}{r}", M, sx // P * r, sy // P * r)
            c.copper(last, p), c.red(last, p)
            last = p
    for k, (x, y, b) in dict(se=(12, 5, "pe8"), sw=(-12, 5, "pw8"), n1=(8, -18, "pn16"), ne=(12, -17, "k_n1"), h1=(-6, -7, "pn8"), h2=(-6, -14, "k_h1"), h3=(-6, -21, "k_h2")).items():
        c.add("k_" + k, M, x, y), c.copper("k_" + k, b), c.red("k_" + k, b)

    def brain(k, row, eye, page, xy, conds, wait):
        """one row: deployer, constant, decider, scanner; xy from the middle pole"""
        d, a, f, e = k + "dep", k + "say", k + "if", k + "eye"
        c.add(d, "blueprint-deployer", -1, row)
        c.add(a, "constant-combinator", -2, row, **constant(dict(X=xy[0] + 1, Y=xy[1] - row, C=1, D=wait, S=200 if page else 1500, **({"P": page} if page else {}))))
        c.add(e, "area-scanner", -5, row, **scanner(eye[0] + 5, eye[1] - row, *eye[2:]))
        kw = count_from(decider(conds, count=True))
        if not page:      # what is short comes in on the red side and goes on as the page
            kw["control_behavior"]["decider_conditions"]["outputs"].append({"signal": sig("P"), "copy_count_from_input": True, "networks": {"red": True, "green": False}})
        c.add(f, "decider-combinator", -4, row, E, **kw)
        c.wire(f, GREEN, e, GREEN), c.wire(f, OGREEN, f, GREEN), c.wire(f, OGREEN, d, GREEN), c.green(d, a)
        c.red(d, "k_h1" if row > -12 else "k_h3")
        if page:
            c.wire(f, RED, d, RED)
    pay = lambda b: [(n, ">=", v, "red") for n, v in b.items()] + [("L", "=", 0, "red")]
    free = [("N", "=", 0, "green"), ("B", "=", 0, "green")]
    for i, (k, (sx, sy)) in enumerate(SIDES.items()):
        brain("S" + k, -1 - i, (sx - 6, sy - 6, 12, 12), 1, (sx, sy), pay(bills["port"]) + free, 1500 + 60 * i)
    for i, (k, (x, y, _)) in enumerate(SITES.items()):
        conds = []
        for j, o in enumerate(flood.ORES):
            g = [(o, ">=", 3000, "green")] + free + pay(flood.BILL) + [(o, "<", NEEDS[o], "red")]
            conds += [("or",) + g[0]] + g[1:] if j else g
        brain("F" + k, -5 - i if i < 4 else -14 - i, (x, y, flood.TW, flood.TH), 10 + i, (x, y), conds, 300 + 30 * i)
    for i, (k, (x, y)) in enumerate(PLOTS.items()):
        noore = [(o, "=", 0, "green") for o in flood.ORES]
        brain("O" + k, -9 - i, (x, y, 21, 16), 0, (x, y), [("P", ">", 0, "red")] + free + noore, 600 + 60 * i)
    # what is short: at most one of these is true
    low = dict(iron=(I, 800), copper=(C_, 1200), steel=(ST, 50))
    enough = lambda *w: [(low[k][0], ">=", low[k][1], "red") for k in w]
    short = lambda k: [(low[k][0], "<", low[k][1], "red")]
    need = dict(iron=(2, short("iron") + [("iron-ore", ">=", 300, "red"), ("coal", ">=", 100, "red")]),
                copper=(3, enough("iron") + short("copper") + [("copper-ore", ">=", 300, "red"), ("coal", ">=", 100, "red")]),
                steel=(4, [(C_, ">=", 500, "red")] + short("steel") + [(I, ">=", 1600, "red"), ("coal", ">=", 100, "red")]),
                mall=(5, enough("iron", "copper", "steel") + [(I, ">=", 2500, "red"), (C_, ">=", 1500, "red"), (X, "<", 100, "red")]),
                science=(18, enough("iron", "copper", "steel") + [(I, ">=", 2500, "red"), (C_, ">=", 1500, "red"), (X, ">=", 200, "red")]))
    last = None
    for i, (k, (page, conds)) in enumerate(need.items()):
        f = c.add("need_" + k, "decider-combinator", -4, -13 - i if i < 4 else -22, E, **decider(conds + pay(bills[k]), out="P", n=page))
        c.wire(f, RED, "k_h2", RED)
        c.wire(f, ORED, last or "One" + "if", ORED if last else RED)
        last = f
    c.wire("Oneif", RED, "Oseif", RED), c.wire("Oseif", RED, "Oswif", RED)
    # the cell's watch: more than a dozen ghosts about it (a few may wait long for a thing that is not made) make signal-L on the long wire
    c.add("watch", "area-scanner", -5, -17, **scanner(-24 + 5, -24 + 17, P, P))
    c.add("busy", "decider-combinator", -4, -17, E, **decider([("G", ">", 12)], out="L"))
    c.wire("watch", GREEN, "busy", GREEN), c.wire("busy", ORED, "k_h2", RED)
    for a, ca, b, cb in c.wires:
        d = math.dist(*[(c.ents[k]["x"], c.ents[k]["y"]) for k in (a, b)])
        assert d <= 9.3, (a, b, d)
    return c


def genome():
    """bills go into brains and wants into the mall, so it is drawn until nothing changes"""
    bills = {"port": {}, "iron": {}, "copper": {}, "steel": {}, "mall": {}, "science": {}}
    for _ in range(3):
        want = {}
        for b in list(bills.values()) + [flood.BILL]:
            for n, v in b.items():
                want[n] = max(want.get(n, 0), v)
        cells = dict(port=port(bills), iron=furnaces("iron-ore", I, 4000), copper=furnaces("copper-ore", C_, 3000), steel=furnaces(I, ST, 200, 3), mall=mall(want), science=science())
        bills = {k: c.bill() for k, c in cells.items()}
        for k in cells:
            if k != "port":
                bills[k][M] -= 1
    tiles = [flood.tile(i, base=6, needs=NEEDS, shy=600) for i in range(4)] + [flood.tile(base=6, needs=NEEDS, shy=600, before=(p[0] - x, p[1] - y)) for x, y, p in SITES.values()]
    return book([c.page(n) for n, c in zip(PAGES + ["science"], [cells[k] for k in PAGES[:5]] + tiles + [cells["science"]])], "tissue"), cells, bills


if __name__ == "__main__":
    from g import G
    book_, cells, bills = genome()
    s = encode(book_)
    for k, b in bills.items():
        print(k, sum(b.values()), b)
    print("genome", len(s), "characters")
    if len(sys.argv) < 2:
        raise SystemExit
    minutes, folder, x0, y0 = int(sys.argv[1]), "tis", -40, 57
    if len(sys.argv) > 2:       # another world: python tissue.py MINUTES SEED
        folder = "tis" + sys.argv[2]
    g = G(folder, fresh=True, seed=int(sys.argv[2]) if len(sys.argv) > 2 else True)
    if len(sys.argv) > 2:       # the first cell goes to open ground: iron under one of its own eyes, the other ores near
        spot = g.j("""(function() local S=game.surfaces.nauvis S.request_to_generate_chunks({0,0},12) S.force_generate_chunk_requests()
          local O={} for _,r in pairs(S.find_entities_filtered{type='resource',name={'iron-ore','copper-ore','coal','stone'}}) do local k=r.name..math.floor(r.position.x/16)..','..math.floor(r.position.y/16) local q=O[k] or {n=0,name=r.name,x=r.position.x,y=r.position.y} q.n=q.n+1 O[k]=q end
          for k,q in pairs(O) do if S.count_entities_filtered{area={{q.x-30,q.y-30},{q.x+30,q.y+30}},force='player'}>0 then O[k]=nil end end      -- not the kit's own mines
          local function eyes(x,y) for _,b in pairs{""" + ",".join("{%d,%d}" % v[:2] for v in SITES.values()) + """} do local n=0 for _,r in pairs(S.find_entities_filtered{name='iron-ore',area={{x+b[1],y+b[2]},{x+b[1]+7,y+b[2]+9}}}) do n=n+r.amount end if n>=3000 then return true end end return false end
          local best for x=-240,240,8 do for y=-240,240,8 do local A={{x-52,y-52},{x+52,y+52}} local B={{x-30,y-30},{x+30,y+30}}
            if S.count_tiles_filtered{area=A,collision_mask='water_tile'}==0 and S.count_entities_filtered{area=A,force='player'}==0 and S.count_entities_filtered{area={{x-10,y-24},{x+6,y+6}},type={'resource','cliff'}}==0 and S.count_entities_filtered{area={{x-23,y+5},{x-1,y+22}},type={'resource','cliff'}}==0 and eyes(x,y) then
              local d={} for _,q in pairs(O) do if q.n>60 then local l=math.sqrt((q.x-x)^2+(q.y-y)^2) d[q.name]=math.min(d[q.name] or 1e9,l) end end
              local w=(d['iron-ore'] or 999)*2+(d['copper-ore'] or 999)*1.5+(d.coal or 999)+(d.stone or 999) if not best or w<best.w then best={w=w,x=x,y=y,d=d} end end end end return best or {} end)()""")
        print("the seed", sys.argv[2], "the spot", spot, flush=True)
        x0, y0 = spot["x"], spot["y"]
    g.lua(f"""local S,F=game.surfaces.nauvis,game.forces.player F.research_all_technologies() S.request_to_generate_chunks({{{x0},{y0}}},9) S.force_generate_chunk_requests()
      for _,e in pairs(S.find_entities_filtered{{force='enemy'}}) do e.destroy() end game.map_settings.enemy_expansion.enabled=false game.map_settings.pollution.enabled=false S.always_day=true
      F.worker_robots_speed_modifier=2 F.worker_robots_storage_bonus=3 rcon.print(1)""")
    for k, (dx, dy) in dict(port=(0, 0), mall=PLOTS["sw"]).items():
        g.lay(encode(cells[k].page(k)), x0 + dx, y0 + dy, ghosts=False)
    kit = {}
    for k, v in dict(port=5, copper=1, iron=1).items():
        for n, m in bills[k].items():
            kit[n] = kit.get(n, 0) + v * m
    for n, m in flood.BILL.items():
        kit[n] = kit.get(n, 0) + 4 * m
    kit.update({I: 4000, C_: 2500, X: 400, ST: 200, "coal": 2000, "stone": 4000, "iron-ore": 2000, "copper-ore": 500})
    vit = {"roboport": 200, "logistic-robot": 4000, "requester-chest": 2000, "passive-provider-chest": 4000}
    kit.update(vit)
    print(g.lua(f"""local S=game.surfaces.nauvis local x,y={x0},{y0} S.create_entity{{name='electric-energy-interface',position={{x-10,y-3}},force='player'}}
      local p=S.find_entities_filtered{{name='roboport',position={{x+3,y+3}}}}[1] p.insert{{name='construction-robot',count=150}} p.insert{{name='logistic-robot',count=200}}
      p.get_or_create_control_behavior().read_items_mode=defines.control_behavior.roboport.read_items_mode.logistics
      local W=defines.wire_connector_id local m=S.find_entity('medium-electric-pole',{{x+.5,y+.5}})
      p.get_wire_connector(W.circuit_red,true).connect_to(m.get_wire_connector(W.circuit_red,true),false)
      local i=0 for n,c in pairs(helpers.json_to_table('{json.dumps(kit)}')) do while c>0 do local b=S.create_entity{{name='passive-provider-chest',position={{x+14.5+i%8,y-13.5+math.floor(i/8)}},force='player'}} c=c-b.insert{{name=n,count=c}} i=i+1 end end
      rcon.print(i..' chests, ghosts '..S.count_entities_filtered{{type='entity-ghost'}})"""))
    print("genome in:", g.genome(x0 - 1, y0 - 1, s))
    print("to learn:", g.lua("""local F=game.forces.player storage_t={} for n,t in pairs(F.technologies) do local ok=#t.research_unit_ingredients==2 and t.research_unit_count>=100 and t.enabled for _,i in pairs(t.research_unit_ingredients) do ok=ok and (i.name=='automation-science-pack' or i.name=='logistic-science-pack') end for _,q in pairs(t.prototype.effects or {}) do ok=ok and q.type~='unlock-recipe' end if ok then storage_t[#storage_t+1]=n t.researched=false end end
      F.worker_robots_speed_modifier=2 F.worker_robots_storage_bonus=3 for _,n in pairs(storage_t) do F.add_research(n) end rcon.print(#storage_t)"""))      # red and green techs are forgotten again, that the labs have something to do
    rows = []
    for m in range(0, minutes, 3):
        g.run(3)
        r = g.j("""(function() local S,F=game.surfaces.nauvis,game.forces.player local h={} for _,w in pairs(F.logistic_networks.nauvis or {}) do for _,n in pairs{'iron-plate','copper-plate','steel-plate','coal','stone','iron-ore','copper-ore','electronic-circuit','medium-electric-pole','electric-mining-drill','inserter','decider-combinator','blueprint-deployer'} do h[n]=(h[n] or 0)+w.get_item_count(n) end end
          local o={t=game.tick/3600,have=h,ghosts=S.count_entities_filtered{type='entity-ghost'},pages={},on={}}
          for _,n in pairs{'roboport','electric-mining-drill','stone-furnace','assembling-machine-1','lab'} do o[n]=S.count_entities_filtered{name=n} end
          for _,l in pairs(remote.call('seed','log')) do if l.k=='deploy' and l.n>0 then o.pages[l.l]=(o.pages[l.l] or 0)+1 end end o.red=F.get_item_production_statistics(S).get_input_count('automation-science-pack') o.green=F.get_item_production_statistics(S).get_input_count('logistic-science-pack')
          if not F.current_research then for _,n in pairs(storage_t or {}) do F.add_research(n) end end local k=0 for _,n in pairs(storage_t or {}) do if F.technologies[n].researched then k=k+1 end end o.techs=k return o end)()""")
        rows.append(r)
        print(m + 3, "ports", r["roboport"], "drills", r["electric-mining-drill"], "furn", r["stone-furnace"], "am", r["assembling-machine-1"], "labs", r["lab"], "red", r["red"], "green", r["green"], "techs", r["techs"], "ghosts", r["ghosts"], r["pages"], " ".join(f"{k[:8]}{v}" for k, v in r["have"].items()), flush=True)
        json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "tissue.json" if folder == "tis" else folder + ".json"), "w"))
    g.g.save("end")
