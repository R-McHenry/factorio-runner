"""Nests are cleared with gun turrets that the spider's robots set down in range and take up again"""
from spider import *
def nests(x0=-600, y0=-400, x1=700, y1=500):
    return jl(f"R={{}} for _,e in pairs(S.find_entities_filtered{{type={{'unit-spawner','turret'}},force='enemy',area={{{{{x0},{y0}}},{{{x1},{y1}}}}}}}) do R[#R+1]={{e.name,math.floor(e.position.x),math.floor(e.position.y)}} end") or []
def gun(p, x, y, mags=10, name="firearm-magazine"):
    p.raw("gun-turret", x, y, 0, items=[{"id": {"name": name}, "items": {"in_inventory": [{"inventory": 1, "stack": 0, "count": mags}]}}])
def strike(nx, ny, sx, sy, n=8, mags=10, sec=60, ammo="firearm-magazine", d=14):
    """n turrets in two rows, d tiles from (nx,ny) on the side of (sx,sy), where the spider stands some way behind them; taken up when the nest is gone"""
    L = math.hypot(sx-nx, sy-ny); ux, uy = (sx-nx)/L, (sy-ny)/L
    p = Plan("strike")
    for i in range(n):
        a, b = d + 2.5*(i//4), (i % 4 - 1.5)*2.5
        gun(p, round(nx+ux*a-uy*b), round(ny+uy*a+ux*b), mags, ammo)
    go((round(nx+ux*(d+30)), round(ny+uy*(d+30)))); p.place(poles=False, show=False)
    go((round(nx+ux*(d+14)), round(ny+uy*(d+14))))
    for k in range(sec//5):
        run(300)
        if not nests(nx-12, ny-12, nx+12, ny+12): break
    print(f"  [{tick()/3600:.1f}m] strike at {nx},{ny}: left", len(nests(nx-12, ny-12, nx+12, ny+12)), "of spawners and worms; turrets standing", lua(f"P(S.count_entities_filtered{{name='gun-turret',position={{{nx},{ny}}},radius=45}})"), "spider health", lua(SP+"P(s.health)"))
def pack_up(nx, ny):
    lua(f"for _,e in pairs(S.find_entities_filtered{{position={{{nx},{ny}}},radius=45,name={{'gun-turret','entity-ghost'}}}}) do if e.name=='gun-turret' then e.order_deconstruction(F) elseif e.ghost_name=='gun-turret' then e.destroy() end end")
    run(900); wait_robots()
def post(pts, mags=10, name="post", ammo="firearm-magazine", near=None):
    """standing guns with ammunition, as ghosts; the spider walks to them if they are out of the robots' reach"""
    p = Plan(name)
    for x, y in pts: gun(p, x, y, mags, ammo)
    r = [s for s in standing(p) if "gun-turret" not in s.split(" on ")[1]]
    if not r: p.place(poles=False, show=False)
    return p
def units(x0=-300, y0=-200, x1=400, y1=300):
    return jl(f"R={{}} for _,e in pairs(S.find_entities_filtered{{type='unit',force='enemy',area={{{{{x0},{y0}}},{{{x1},{y1}}}}}}}) do R[#R+1]={{math.floor(e.position.x),math.floor(e.position.y)}} end") or []
def waves(nx, ny, sx, sy, plan, mags=7, ammo="piercing-rounds-magazine"):
    """rows of guns that step toward a nest under each other's cover. plan: [(distance of the row's front, how many, seconds)]. Nothing is taken up in between"""
    L = math.hypot(sx-nx, sy-ny); ux, uy = (sx-nx)/L, (sy-ny)/L
    for d, n, sec in plan:
        go((round(nx+ux*(d+20)), round(ny+uy*(d+20)))); p = Plan("wave")
        for i in range(n):
            a, b = d + 2*(i//8), (i % 8 - 3.5)*2
            gun(p, round(nx+ux*a-uy*b), round(ny+uy*a+ux*b), mags, ammo)
        p.place(poles=False, show=False); go((round(nx+ux*(d+13)), round(ny+uy*(d+13))))
        for k in range(sec//5):
            run(300)
            if not nests(nx-20, ny-20, nx+20, ny+20): break
        T = trunk(); print(f"  [{tick()/3600:.1f}m] wave at {d}: nest left", len(nests(nx-20, ny-20, nx+20, ny+20)), "biters", len(units(nx-50, ny-50, nx+50, ny+50)), "guns", lua(f"P(S.count_entities_filtered{{name='gun-turret',position={{{nx},{ny}}},radius=50}})"), "ghosts", lua(f"P(S.count_entities_filtered{{name='entity-ghost',position={{{nx},{ny}}},radius=50}})"), "robots", T.get("construction-robot"), "health", lua(SP+"P(s.health)"))
def alarm(verbose=True):
    """what died and is not yet standing again (ghosts by place), machines without power by place, and biters near the base"""
    g = jl("R={} for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do local k=math.floor(e.position.x/40)*40 ..','..math.floor(e.position.y/40)*40 R[k]=(R[k] or 0)+1 end")
    d = jl("R={} for _,e in pairs(S.find_entities_filtered{force=F,type={'inserter','assembling-machine','mining-drill','lab','roboport'}}) do if e.status==defines.entity_status.no_power or e.status==defines.entity_status.not_plugged_in_electric_network then local k=math.floor(e.position.x/40)*40 ..','..math.floor(e.position.y/40)*40 R[k]=(R[k] or 0)+1 end end")
    print("  dead or unbuilt", g, "| dark", d, "| biters", units(-250, -100, 340, 210)[:12]); return g, d
def collect(nx, ny):
    """takes up every gun round (nx,ny), walking to those left"""
    pack_up(nx, ny); q = f"R={{}} for _,e in pairs(S.find_entities_filtered{{to_be_deconstructed=true,position={{{nx},{ny}}},radius=45}}) do R[#R+1]={{e.position.x,e.position.y}} end"
    for i in range(8):
        L = jl(q)
        if not L: break
        go((round(L[0][0])+3, round(L[0][1]))); run(300)
    wait_robots(); T = trunk(); print("  guns", T.get("gun-turret"), "rounds", T.get("piercing-rounds-magazine"), "robots", T.get("construction-robot"))
def rearm(low=5, n=10, ammo="piercing-rounds-magazine"):
    """calls rounds for every standing gun that holds fewer than `low`; returns those out of the robots' reach"""
    L = jl(f"""R={{}} for _,e in pairs(S.find_entities_filtered{{name='gun-turret',force=F}}) do local i=e.get_inventory(1) local c=i.get_item_count() if c<{low} then
      for _,q in pairs(S.find_entities_filtered{{name='item-request-proxy',position=e.position,radius=1}}) do q.destroy() end
      local nm=(i[1].valid_for_read and i[1].name) or '{ammo}'
      S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name=nm}},items={{in_inventory={{{{inventory=defines.inventory.turret_ammo,stack=0,count={n}-c}}}}}}}}}}}}
      if not S.find_logistic_network_by_position(e.position,F) then local near=false for _,r in pairs(S.find_entities_filtered{{type='roboport',force=F}}) do if math.abs(r.position.x-e.position.x)<54 and math.abs(r.position.y-e.position.y)<54 then near=true end end if not near then R[#R+1]={{e.position.x,e.position.y}} end end end end""") or []
    print("  guns that wait for the spider:", L); return L
def arms_left(): return jl(SP + "R={math.floor(s.health),s.get_inventory(defines.inventory.spider_ammo).get_item_count()+s.get_inventory(defines.inventory.spider_trunk).get_item_count('rocket')+s.get_inventory(defines.inventory.spider_trunk).get_item_count('explosive-rocket'),math.floor(s.position.x),math.floor(s.position.y)}")
def siege(nx, ny, sx, sy, r=30, keep_off=32, low=1300, maxmin=8, spare=6):
    """the spider shells a nest with rockets from beyond the worms' reach: it stands `keep_off` tiles from the nearest building of the nest,
    coming from the side of (sx,sy), moves on as they fall, and walks home when its health or its rockets run low. True when the nest is gone"""
    q = f"nests({nx-r},{ny-r},{nx+r},{ny+r})"; last, stuck = None, 0; fire(True)
    for k in range(maxmin*12):
        N = nests(nx-r, ny-r, nx+r, ny+r); h, a, x, y = arms_left()
        if (k % 6 == 0) or not N: print(f"  [{tick()/3600:.1f}m] siege {nx},{ny}: buildings {len(N)} health {h} rockets {a} at {x},{y} biters", len(units(nx-50, ny-50, nx+50, ny+50)))
        if not N: return True
        if h < low or a <= spare: print("  falls back"); go((sx, sy)); go((36, 26)); return False
        d, bx, by = min((math.hypot(b-x, c-y), b, c) for _, b, c in N)
        stuck = stuck+1 if last == (x, y) and d > keep_off+3 else 0; last = (x, y)
        if stuck > 4: print(f'  stuck at {x},{y}, {d:.0f} from the nest'); return False
        if d > keep_off+2 or d < keep_off-5:
            L = math.hypot(x-bx, y-by) or 1; t = (round(bx+(x-bx)/L*keep_off), round(by+(y-by)/L*keep_off))
            lua(SP + f"s.autopilot_destination={{{t[0]},{t[1]}}}")
        run(300)
    print("  time over:", len(nests(nx-r, ny-r, nx+r, ny+r)), "left"); go((sx, sy)); return False
def campaign(targets, load=600, need=200, tries=3):
    """sieges one nest after another, each from the side given: [(nx,ny,sx,sy)]; goes home for rockets in between"""
    done = []
    for t in targets:
        for k in range(tries):
            if arms_left()[1] < need or arms_left()[0] < 2000: stockup({"rocket": load, "repair-pack": 30}, maxmin=5)
            r = siege(*t, maxmin=6)
            if r: done.append(t); break
            if arms_left()[1] >= need and arms_left()[0] > 2500: break
    print("  nests gone:", done); return done
def clusters(reach=130):
    """nests grouped, those within `reach` tiles of our own machines first; [(x, y, how many, distance to ours, our nearest place)]"""
    own = jl("R={} for _,e in pairs(S.find_entities_filtered{force=F,type={'assembling-machine','furnace','mining-drill','electric-pole','chemical-plant'}}) do local k=math.floor(e.position.x/20)..','..math.floor(e.position.y/20) R[k]={math.floor(e.position.x),math.floor(e.position.y)} end").values()
    left, out = [tuple(n[1:]) for n in nests()], []
    while left:
        g = [left.pop()]
        for a in g:
            for b in [b for b in left if math.hypot(a[0]-b[0], a[1]-b[1]) < 16]: left.remove(b); g.append(b)
        x, y = sum(a[0] for a in g)//len(g), sum(a[1] for a in g)//len(g)
        d, ox, oy = min((math.hypot(x-a, y-b), a, b) for a, b in own); out.append((x, y, len(g), round(d), (ox, oy)))
    return sorted([c for c in out if c[3] <= reach], key=lambda c: c[3])
def sweep(n=3, reach=130):
    """the spider goes out against the nearest nests"""
    L = clusters(reach); print("  nests near us:", [c[:4] for c in L]); t = []
    for x, y, k, d, (ox, oy) in L[:n]:
        f = min(1, max(0, (d-60)/max(d, 1))); t.append((x, y, round(ox+(x-ox)*f), round(oy+(y-oy)*f)))
    return campaign(t) if t else []
def hunt(x0, y0, x1, y1, tries=6, low=1000):
    """walks to within launcher reach of loose biters in the box until none is left"""
    fire(True)
    for k in range(tries):
        U = units(x0, y0, x1, y1)
        if not U or arms_left()[1] < 4 or arms_left()[0] < low: break
        X, Y = pos()[:2]; bx, by = min(U, key=lambda u: math.hypot(u[0]-X, u[1]-Y)); d = math.hypot(bx-X, by-Y)
        if d > 30: go((round(bx+(X-bx)*28/d), round(by+(Y-by)*28/d)))
        fire(True); run(420)
    print("  hunt: left", len(units(x0, y0, x1, y1)), arms_left())
def raiders(reach=45):
    """loose biters within `reach` of our machines, grouped by 40-tile squares: [(x, y, how many)]"""
    return jl(f"""R={{}} local g={{}} for _,u in pairs(S.find_entities_filtered{{type='unit',force='enemy'}}) do local k=math.floor(u.position.x/40)..','..math.floor(u.position.y/40) if not g[k] then g[k]={{u.position.x,u.position.y,0,u}} end g[k][3]=g[k][3]+1 end
      for _,v in pairs(g) do if S.count_entities_filtered{{force=F,position={{v[1],v[2]}},radius={reach},type={{'assembling-machine','furnace','mining-drill','boiler','generator','chemical-plant','oil-refinery','lab','roboport','transport-belt','straight-rail','electric-pole'}},limit=1}}>0 then R[#R+1]={{math.floor(v[1]),math.floor(v[2]),v[3]}} end end""") or []
def guard(minutes, need=40, idle=None):
    """time moves on; whenever raiders come near, the spider goes out, shoots them and comes home for rockets"""
    t0 = tick()
    while tick()-t0 < minutes*3600:
        g = sorted(raiders(), key=lambda v: -v[2])
        g = [v for v in g if not (-30 < v[0] < 90 and -25 < v[1] < 50)] or g
        if g and arms_left()[1] >= need and arms_left()[0] > 900:
            print(f"  [{tick()/3600:.0f}m] raiders", g[:4]); x, y, n = g[0]; hunt(x-45, y-45, x+45, y+45, 4)
        elif arms_left()[1] < 300 or arms_left()[0] < 2300:
            stockup({"explosive-rocket": 500, "repair-pack": 20}, maxmin=.5); run(1200)
        else: run(1800)
        if idle: idle()
