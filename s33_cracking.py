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
def watts():
    """megawatts the steam plant really gave in the last minute"""
    return jl("local p=S.find_entities_filtered{type='electric-pole',position={300,-3},radius=2}[1] R={math.floor(p.electric_network_statistics.get_flow_count{name='steam-engine',category='output',precision_index=defines.flow_precision_index.one_minute}*60/1e5)/10}")[0]
PLANT = (370, -230, 430, -140)
def round33():
    """chores, stranded engines, and the plant: parts missing there are put back at once"""
    round30(); W = wants(PLANT); key = {"pipe", "pipe-to-ground", "boiler", "transport-belt", "fast-transport-belt", "underground-belt", "inserter", "fast-inserter", "offshore-pump", "medium-electric-pole", "big-electric-pole"}
    if watts() < 25 or key & set(W):
        print(f"  !! plant {watts()} MW, missing", W)
        mendbox(PLANT, (396, -185), (398, -200), (398, -212), (385, -155), extra={"piercing-rounds-magazine": 100}, stay=8)
def rocket_shop():
    """four machines on explosive rockets, two on plain ones"""
    also(57, 12, explosives=12)
    return recipe(39.5, 15.5, "explosive-rocket", 37.5, 15.5, 600), recipe(30.5, 18.5, "explosive-rocket", 32.5, 18.5, 600), recipe(57.5, 9.5, "rocket", 59.5, 9.5, 200)
NW = [(388, -211), (384, -211), (376, -203), (376, -197), (376, -190), (392, -212), (396, -211)]
def rounds(low=8, n=20):
    """the spider walks round the guns out of the robots' reach that run low, with rounds for all of them"""
    L = [tuple(v) for v in rearm(low, n)]
    if not L: return 0
    stockup({"piercing-rounds-magazine": min(400, n*len(L)), "explosive-rocket": 600, "repair-pack": 50}, maxmin=.7)
    x, y = pos()[:2]
    while L:
        b = min(L, key=lambda v: math.hypot(v[0]-x, v[1]-y)); near_ = [v for v in L if math.hypot(v[0]-b[0], v[1]-b[1]) < 18]; L = [v for v in L if v not in near_]
        x, y = b; go((round(x)+3, round(y))); run(420)
    return 1
def more_light():
    """two more light oil crackers to the west: the first two could not keep up and the light oil stopped the refineries"""
    p = Plan("more light"); q = lambda *t: [p.add("pipe", x, y) for x, y in t]
    q(*[(x, -15) for x in range(80, 92)], (86, -14), (86, -13), (80, -14), (80, -13))
    q((89, -13), (88, -13), (84, -13), (83, -13), (82, -13), (78, -13)); dive(p, 87, -13, 85, -13); dive(p, 81, -13, 79, -13)
    q((84, -9), (78, -9)); dive(p, 85, -9, 89, -9); dive(p, 79, -9, 83, -9)
    for x in (84, 78): p.add("chemical-plant", x, -12, N, recipe="light-oil-cracking")
    poles(p, [(88, -11), (82, -11)]); return p
def jack_modules():
    """two speed modules in each of the seven southern pumpjacks"""
    stockup({"speed-module": 14, "explosive-rocket": 600, "repair-pack": 50}, maxmin=.6)
    n = lua("local n=0 for _,e in pairs(S.find_entities_filtered{name='pumpjack',area={{150,220},{210,260}}}) do local i=e.get_inventory(defines.inventory.mining_drill_modules) for k=1,#i do if not i[k].valid_for_read then S.create_entity{name='item-request-proxy',position=e.position,force=F,target=e,modules={{id={name='speed-module'},items={in_inventory={{inventory=defines.inventory.mining_drill_modules,stack=0,count=1},{inventory=defines.inventory.mining_drill_modules,stack=1,count=1}}}}}} n=n+1 break end end end P(n)")
    go((172, 236)); run(500); go((186, 234)); run(500)
    return n, jl("R={} for _,e in pairs(S.find_entities_filtered{name='pumpjack',area={{150,220},{210,260}}}) do R[#R+1]=e.get_inventory(defines.inventory.mining_drill_modules).get_item_count() end")
def better(recipe_, n, box=(165, -60, 262, 25)):
    """n of the plain machines on a recipe go up to assembling machine 2 (the upgrade planner's order)"""
    return lua(f"local n=0 for _,e in pairs(S.find_entities_filtered{{name='assembling-machine-1',area={{{{{box[0]},{box[1]}}},{{{box[2]},{box[3]}}}}}}}) do local r=e.get_recipe() if n<{n} and r and r.name=='{recipe_}' and e.order_upgrade{{target='assembling-machine-2',force=F}} then n=n+1 end end P('up',n)")
def second_water():
    """a second offshore pump with its own pipe, nine tiles west of the first: either one alone feeds all boilers"""
    p = Plan("second water"); p.add("offshore-pump", 396, -221, N); dive(p, 396, -220, 396, -210); dive(p, 396, -209, 396, -204)
    for x in range(396, 400): p.add("pipe", x, -203)
    return p
KINDS = {"space-science-pack": ["speed-module-2", "productivity-module-2", "planet-discovery-gleba", "landing-pad-unloading-bay"],
         "military-science-pack": ["laser-weapons-damage-3", "laser-shooting-speed-3", "laser-weapons-damage-4", "laser-shooting-speed-4"],
         "production-science-pack": ["inserter-capacity-bonus-5", "logistics-3", "steel-plate-productivity", "automation-3", "braking-force-4"],
         "utility-science-pack": ["military-4", "physical-projectile-damage-6", "weapon-shooting-speed-6", "stronger-explosives-4"]}
LIKE = ['laser-weapons-damage-6','laser-shooting-speed-6','physical-projectile-damage-7','stronger-explosives-5','research-speed-6','advanced-combinators','toolbelt','automobilism','battery-equipment','belt-immunity-equipment','gate','night-vision-equipment','radar','lamp','quality-module-2','efficiency-module-2',"steel-plate-productivity", "braking-force-4", "mining-productivity-3", "research-speed-6", "worker-robots-speed-5", "laser-weapons-damage-4", "laser-shooting-speed-4", "military-4", "physical-projectile-damage-6", "stronger-explosives-4", "weapon-shooting-speed-6",
        "mining-productivity-4", "laser-weapons-damage-5", "laser-shooting-speed-5", "quality-module", "efficiency-module", "personal-roboport-equipment"]
def juggle():
    """red, green and blue are plentiful, the other packs are not: a technology is worth the scarcest pack it needs that lies in the store; the current one stays while that is over 30"""
    r = jl("""local st={} for _,k in pairs{'military-science-pack','production-science-pack','utility-science-pack','space-science-pack'} do local n=0 for _,w in pairs(F.logistic_networks.nauvis) do n=n+math.max(0,w.get_item_count(k)) end st[k]=n end
      local function worth(t) local m=100 local rare=false for _,i in pairs(t.research_unit_ingredients) do if st[i.name] then m=rare and math.min(m,st[i.name]) or st[i.name] rare=true end end return rare and m or 45 end
      local now=F.current_research if now and worth(now)>30 and #F.research_queue>2 then R={'-'} else
      local L={} for i,n in ipairs({"""+",".join(f"'{t}'" for t in LIKE)+"""}) do local t=F.technologies[n] if t and not t.researched and t.enabled then local ok=true for _,p in pairs(t.prerequisites) do if not p.researched then ok=false end end if ok then L[#L+1]={n,worth(t)-i*.01} end end end
      table.sort(L,function(a,b) return a[2]>b[2] end) local q={} for i=1,math.min(7,#L) do q[i]=L[i][1] end F.research_queue=q R={q[1] or '-',L[1] and L[1][2] or 0,st} end""")
    if r and r[0] != "-": print("  research", r)
def round34(): round33(); juggle()
