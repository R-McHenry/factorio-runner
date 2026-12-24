"""Stage 33: the four home refineries go from basic to advanced processing. Pipes drawn by hand: water along y -26, light oil
along y -16, heavy oil along y -14; one heavy and two light crackers south of the refineries give their gas to the old gas main."""
from s32_robots_fuel import *
CX = (98, 106, 114, 122)
def dive(p, x0, y0, x1, y1):
    """a pair of pipes to ground between two tiles in one row or column, each opening away from the other"""
    if y0 == y1: a, b = (12, 4) if x0 < x1 else (4, 12)
    else: a, b = (0, 8) if y0 < y1 else (8, 0)
    assert abs(x0-x1)+abs(y0-y1) <= 10, (x0, y0, x1, y1)
    p.add("pipe-to-ground", x0, y0, a); p.add("pipe-to-ground", x1, y1, b)
def cracking():
    p = Plan("cracking"); q = lambda *t: [p.add("pipe", x, y) for x, y in t]
    # water: a tap in the works' water line at x 95, up column 94 to the refineries
    p.add("pipe-to-ground", 94, -7, 4); q((95, -7)); p.add("pipe-to-ground", 96, -7, 12)
    dive(p, 95, -8, 95, -12) if False else None
    p.add("pipe-to-ground", 95, -8, 8); p.add("pipe-to-ground", 95, -12, 0)
    q((95, -13), (96, -13), (94, -13), (90, -13)); dive(p, 93, -13, 91, -13); dive(p, 97, -13, 105, -13); q((106, -13))
    p.add("pipe-to-ground", 94, -14, 8); p.add("pipe-to-ground", 94, -24, 0)
    q((94, -25), (94, -26), (95, -26), (96, -26), (97, -26), (98, -26), (99, -26), (107, -26), (115, -26), (123, -26))
    dive(p, 100, -26, 106, -26); dive(p, 108, -26, 114, -26); dive(p, 116, -26, 122, -26)
    for c in CX: p.add("pipe-to-ground", c+1, -23, 8); p.add("pipe-to-ground", c+1, -25, 0)
    # light oil
    for c in CX: q((c, -17), (c, -16))
    dive(p, 99, -16, 104, -16); q((105, -16)); dive(p, 107, -16, 113, -16); dive(p, 115, -16, 121, -16)
    q((98, -15), (98, -14), (98, -13), *[(x, -15) for x in range(92, 98)], (92, -14), (92, -13))
    # heavy oil
    for c in CX: q(*[(c+2, y) for y in (-17, -16, -15, -14)])
    dive(p, 101, -14, 107, -14); dive(p, 109, -14, 115, -14); dive(p, 117, -14, 123, -14); q((108, -13))
    # crackers, middle tiles (91,-11), (97,-11), (107,-11)
    for x, r in ((90, "light-oil-cracking"), (96, "light-oil-cracking"), (106, "heavy-oil-cracking")): p.add("chemical-plant", x, -12, N, recipe=r)
    q((106, -9), (105, -9)); p.add("pipe-to-ground", 105, -10, 8); p.add("pipe-to-ground", 105, -15, 0)
    q((90, -9), (96, -9), (96, -8), (108, -8), (109, -8)); dive(p, 91, -9, 95, -9); dive(p, 97, -8, 107, -8)
    poles(p, [(95, -11), (103, -12)]); return p
def advanced():
    """once all pipes stand"""
    return lua("local n=0 for _,e in pairs(S.find_entities_filtered{name='oil-refinery',area={{90,-25},{130,-15}}}) do e.set_recipe('advanced-oil-processing') n=n+1 end P(n)")
def empty_requester(x, y):
    """takes a requester chest down, so the spider's robots get what lies in it, and draws it again with the same list"""
    q = jl(f"local e=S.find_entities_filtered{{name='requester-chest',position={{{x+.5},{y+.5}}},radius=.5}}[1] local p=e.get_logistic_point(defines.logistic_member_index.logistic_container) R={{}} for _,f in pairs(p.filters or {{}}) do if f.count>0 then R[f.name]=f.count end end e.order_deconstruction(F)")
    for i in range(12):
        run(60)
        if not jl(f"R={{#S.find_entities_filtered{{name='requester-chest',position={{{x+.5},{y+.5}}},radius=.5}}}}")[0]: break
    p = Plan("chest again"); p.chest(x, y, "requester-chest", req=q); p.place(); return q
