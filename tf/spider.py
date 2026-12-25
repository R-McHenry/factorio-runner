"""The kit's spidertron: ask(items) sets its requests, go(points) walks it, build(points) walks a line of ghosts and stays at each until they stand."""
from bp import *
import math
SP = "local s=S.find_entities_filtered{name='spidertron',force=F}[1] "
def ask(**items):
    items = {k.replace("_", "-"): v for k, v in items.items()}
    t = "{" + ",".join(f"['{k}']={v}" for k, v in items.items()) + "}"
    return lua(SP + f"local p for _,q in pairs(s.get_logistic_point()) do if q.mode==defines.logistic_mode.requester or q.mode==defines.logistic_mode.buffer then p=q end end local c=p.get_section(1) or p.add_section() for i=c.filters_count,1,-1 do c.clear_slot(i) end local i=0 for n,k in pairs({t}) do i=i+1 c.set_slot(i,{{value={{type='item',name=n,quality='normal',comparator='='}},min=k,max=k}}) end P('spider asks',i)")
def trunk(): return jl(SP + "R={} for _,c in pairs(s.get_inventory(defines.inventory.spider_trunk).get_contents()) do R[c.name]=c.count end")
def pos(): return jl(SP + "R={s.position.x,s.position.y,#s.autopilot_destinations}")
def fire(on):
    """automatic launchers. Off inside the base: explosive rockets hit our own buildings and robots too"""
    return lua(SP + f"s.vehicle_automatic_targeting_parameters={{auto_target_without_gunner={str(on).lower()},auto_target_with_gunner={str(on).lower()}}} P(s.vehicle_automatic_targeting_parameters.auto_target_without_gunner)")
def _clear(a, b, nests, gap=48):
    """does the straight walk a-b keep `gap` tiles from every nest (nests close to either end do not count)"""
    dx, dy = b[0]-a[0], b[1]-a[1]; l2 = dx*dx+dy*dy or 1
    for nx, ny in nests:
        t = max(0, min(1, ((nx-a[0])*dx+(ny-a[1])*dy)/l2))
        if math.hypot(a[0]+t*dx-nx, a[1]+t*dy-ny) < gap: return False
    return True
def detour(a, b):
    """one point between a and b that leads round the nests; the spidertron died at minute 3231 walking straight through one"""
    N_ = jl("R={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type={'unit-spawner','turret'},force='enemy'}) do R[#R+1]={e.position.x,e.position.y} end") or []
    N_ = [n for n in N_ if math.hypot(n[0]-a[0], n[1]-a[1]) > 62 and math.hypot(n[0]-b[0], n[1]-b[1]) > 62]
    if _clear(a, b, N_): return []
    d = math.hypot(b[0]-a[0], b[1]-a[1]) or 1; ux, uy = -(b[1]-a[1])/d, (b[0]-a[0])/d; C = [(36, 26)]
    for f in (.3, .5, .7):
        for k in (60, 100, 150, 210): C += [(a[0]+f*(b[0]-a[0])+s*k*ux, a[1]+f*(b[1]-a[1])+s*k*uy) for s in (1, -1)]
    C = [c for c in C if _clear(a, c, N_) and _clear(c, b, N_)]
    return [min(C, key=lambda c: math.hypot(c[0]-a[0], c[1]-a[1])+math.hypot(c[0]-b[0], c[1]-b[1]))] if C else [(36, 26)]
def go(*pts, maxmin=4):
    if len(pts) == 1: p_ = pos(); pts = tuple((round(x), round(y)) for x, y in detour(p_[:2], pts[0]))+tuple(pts)
    x, y = pts[-1]; p0 = pos(); home = lambda x, y: -30 < x < 100 and -30 < y < 60
    fire(not (home(x, y) or home(p0[0], p0[1])))
    wait_robots(20)
    for i, (x, y) in enumerate(pts): lua(SP + (f"s.autopilot_destination={{{x},{y}}}" if i == 0 else f"s.add_autopilot_destination({{{x},{y}}})"))
    t = 0; q = None; still = 0
    while t < maxmin*60:
        run(60); t += 1
        p = pos()
        if p[2] == 0: return p
        still = still+1 if q and abs(p[0]-q[0])+abs(p[1]-q[1]) < .5 else 0; q = p
        if still > 8: break
    print("  spider stuck or still walking", p); return p
def near(r=20): return int(lua(SP + f"P(S.count_entities_filtered{{name='entity-ghost',position=s.position,radius={r}}}+S.count_entities_filtered{{to_be_deconstructed=true,position=s.position,radius={r}}})"))
def wait_robots(maxsec=30):
    """the spider does not walk off while its robots are in the air"""
    for i in range(maxsec//2):
        if int(lua(SP + "local r=0 for _,c in pairs(S.find_entities_filtered{name='construction-robot',position=s.position,radius=45}) do if c.logistic_network and c.logistic_network.cells[1] and c.logistic_network.cells[1].owner==s then r=r+1 end end P(r)")) == 0: break
        run(120)
def build(*pts, stay=90, r=19):
    """at each point stays until no ghost is left within r tiles, or `stay` seconds"""
    for pt in pts:
        wait_robots(); go(pt); t = 0; last = None
        while t < stay:
            n = near(r)
            if n == 0: break
            run(120); t += 2
        if n: print(f"  spider at {pt}: {n} left near by")
if __name__ == "__main__": print(pos(), trunk())
RAILS = {"straight-rail": 1, "half-diagonal-rail": 2, "curved-rail-a": 3, "curved-rail-b": 3}
def wants(box):
    """what the ghosts in a box take, as items"""
    g = jl(f"R={{}} for _,e in pairs(S.find_entities_filtered{{name='entity-ghost',area={{{{{box[0]},{box[1]}}},{{{box[2]},{box[3]}}}}}}}) do R[e.ghost_name]=(R[e.ghost_name] or 0)+1 for _,r in pairs(e.insert_plan or {{}}) do local n=0 for _,q in pairs(r.items.in_inventory) do n=n+(q.count or 1) end R[r.id.name]=(R[r.id.name] or 0)+n end end") or {}
    b = {}
    for n, c in g.items():
        k, m = ("rail", RAILS[n]) if n in RAILS else (n, 1)
        b[k] = b.get(k, 0) + c*m
    return b
def stockup(b, home=(36, 26), maxmin=6, keep=True):
    """at home: asks for the bill b, waits till the trunk holds it or the store has no more"""
    go(home); ask(**{"explosive-rocket": 400, **b, "construction-robot": 20}); t = 0   # rockets always: what is not asked for is thrown out, launchers included
    while t < maxmin*60:
        run(300); t += 5
        T, st = trunk(), stock()
        lack = {k: v-T.get(k, 0) for k, v in b.items() if T.get(k, 0) < v}
        if not any(st.get(k, 0) > 0 for k in lack): break
    if lack: print("  not to be had:", lack)
    return lack
def job(box, pts, rounds=3, stay=60, home=(36, 26), maxmin=6):
    """the spider takes on what the ghosts in the box need, walks the points, and comes back for more until they stand"""
    for r in range(rounds):
        b = wants(box)
        if not b: break
        lack = stockup(b, home, maxmin)
        if lack and all(lack.get(k, 0) >= v for k, v in b.items()): print("  nothing to be had"); break
        build(*pts, stay=stay)
    left = wants(box); print(f"  [{tick()/3600:.1f}m] job {box}: left {left}"); return left

def gather():
    """robots left behind run flat and crawl after the spider: it walks to them and waits till they are aboard"""
    q = "R={} for _,e in pairs(S.find_entities_filtered{name='construction-robot'}) do if e.energy<1000 then R[#R+1]={e.position.x,e.position.y} end end"
    for k in range(4):
        L = jl(q) or []
        if not L: break
        x, y = L[0]; go((x, y)); run(600)
    print("  robots aboard:", trunk().get("construction-robot", 0))
def clear(box, stay=60):
    """walks to what is ordered out inside a box and stays until it is gone"""
    q = f"R={{}} for _,e in pairs(S.find_entities_filtered{{to_be_deconstructed=true,area={{{{{box[0]},{box[1]}}},{{{box[2]},{box[3]}}}}}}}) do R[#R+1]={{e.position.x,e.position.y}} end"
    for k in range(12):
        L = jl(q) or []
        if not L: break
        x, y = L[0]; build((x+4, y), stay=stay)
    print("  left to clear:", len(jl(q) or []))
