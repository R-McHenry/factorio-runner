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
