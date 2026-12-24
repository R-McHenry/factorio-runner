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
