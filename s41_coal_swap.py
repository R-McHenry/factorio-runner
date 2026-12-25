"""The far coal mine: the row at y=-153.5 gives its coal to the trains instead of the steam plant; a new row further south feeds the plant."""
from s40_more_steel import *
def ends():
    """what stands where the row met the plant's belt"""
    return jl("R={} for _,e in pairs(S.find_entities_filtered{type={'transport-belt','splitter','underground-belt'},area={{380,-155},{407,-150}}}) do R[#R+1]={e.name,e.position.x,e.position.y,e.direction} end")
def unhook():
    """robots take the pieces that joined the row to the plant's belt"""
    return lua("local n=0 for _,e in pairs(S.find_entities_filtered{type={'transport-belt','splitter','underground-belt'},area={{398.6,-154},{401.9,-152}}}) do e.order_deconstruction(F) n=n+1 end for _,e in pairs(S.find_entities_filtered{type={'transport-belt','underground-belt'},area={{403.1,-154},{405.9,-152.1}}}) do e.order_deconstruction(F) n=n+1 end P(n)")
def row_west():
    return lua("local n=0 for _,e in pairs(S.find_entities_filtered{type='transport-belt',area={{382,-154},{398.6,-153}}}) do e.direction=defines.direction.west n=n+1 end P(n)")
def south_row():
    p = Plan("south coal row")
    p.belt([(388, -138), (405, -138), (405, -151)])
    for x in (389.5, 392.5, 395.5, 398.5): p.raw("electric-mining-drill", x, -139.5, 8)
    for x in (390.5, 395.5, 401.5): p.raw("electric-mining-drill", x, -135.5, 0)
    return p
def fuel_to_belt():
    """Fe smelter 2: the coal of the first wagon ended in the engines' fuel chest (338.5,75.5); a hand and a short loop bring it onto the coal lane too"""
    lua("for _,e in pairs(S.find_entities_filtered{type='transport-belt',position={336.5,76.5}}) do e.order_deconstruction(F) end for _,e in pairs(S.find_entities_filtered{type='electric-pole',position={337.5,75.5}}) do e.order_deconstruction(F) end P(1)"); run(600)
    p = Plan("fuel chest to belt")
    p.add("fast-transport-belt", 336, 75, N)
    p.add("fast-transport-belt", 336, 74, W); p.add("fast-transport-belt", 335, 74, S); p.add("fast-transport-belt", 335, 75, S); p.add("fast-transport-belt", 335, 76, S); p.add("fast-transport-belt", 335, 77, E)
    p.ins(337, 75, W, "fast-inserter"); p.add("medium-electric-pole", 337, 76)
    return p
from s28_more_trains import new_train, go_group, calls
def steel_iron_two():
    """a second train takes iron to the 48 furnaces of the steel works"""
    return new_train("Iron to steel 2", "iron-plate", "Iron", "Steel works", c=-145)
def steel_iron_go():
    print(go_group("Iron to steel 2", "iron-plate"))
    return calls("Iron to steel 2", [("Iron", {"iron-plate": 6000}, 90), ("Steel works", "empty", 45)], "Iron")
def routes():
    """coal to the oil works first; steel to the west works again"""
    print(calls("Coal 2", [("Coal mine", {"coal": 3000}, 120), ("Oil works", "empty", 60), ("Steel works", "empty", 60)], "Oil works"))
    print(calls("Steel", [("Steel", {"steel-plate": 1500}, 90), ("Home goods", "empty", 40), ("Blue works goods", "empty", 30), ("West oil", "empty", 30)]))
def fuel_loop(x, side, kind="fast-transport-belt"):
    """the same loop for any smelter stop: x is the tile of its fuel chest (y 75), side -1 when the furnaces' belt lies west of it, 1 when east.
    Hand and loop lie between the chest and the head of the belt at (x+2*side, 77)"""
    b, o = x+2*side, x+3*side; p = Plan(f"fuel loop {x}")
    out, back = (W, E) if side < 0 else (E, W)
    p.add(kind, b, 75, N); p.add(kind, b, 74, out)
    for y in (74, 75, 76): p.add(kind, o, y, S)
    p.add(kind, o, 77, back); p.ins(x+side, 75, out, "fast-inserter"); p.add("medium-electric-pole", x+side, 76); return p
def loop_room(x, side):
    x0, x1 = sorted((x+side, x+3*side))
    return jl(f"R={{}} for _,e in pairs(S.find_entities_filtered{{area={{{{{x0},73}},{{{x1+1},79}}}}}}) do if e.type~='resource' and e.type~='logistic-robot' and e.type~='construction-robot' then R[#R+1]={{e.name,e.position.x,e.position.y,e.direction}} end end")
LOOPS = ((230, -1), (235, 1), (102, -1), (107, 1), (166, -1), (171, 1))
def clear_heads(L=LOOPS):
    for x, s in L: lua(f"for _,e in pairs(S.find_entities_filtered{{type='transport-belt',position={{{x+2*s+.5},76.5}}}}) do e.order_deconstruction(F) end for _,e in pairs(S.find_entities_filtered{{type='electric-pole',position={{{x+s+.5},75.5}}}}) do e.order_deconstruction(F) end P(1)")
def lay_loops(L=LOOPS):
    for x, s in L:
        p = fuel_loop(x, s); print(x, standing(p)); p.place(poles=False)
def robots_out(n=60):
    """the roboport at (40,30) held 348 idle construction robots and the spidertron none: a filtered hand lifts them into storage while under n lie there"""
    lua("local e=S.find_entities_filtered{name='requester-chest',position={43.5,29.5}}[1] local c=e.get_logistic_sections().get_section(1) for i=c.filters_count,1,-1 do c.clear_slot(i) end P(1)")
    p = Plan("robots out"); p.ins(40, 27, N, "fast-inserter", filters=[{"index": 1, "name": "construction-robot", "quality": "normal", "comparator": "="}], use_filters=True)
    p.add("storage-chest", 40, 26); return p
def heal_trains():
    """one train that lost its engine at `Coal mine` stood by hand on the stop; the next train waited for that stop out on the ring, and in ten minutes all 22 stood (minute ~2885).
    A lost engine comes back, gets fuel, and a train that waits at the coal mine for a full stop is sent on"""
    from s37_oil_boost import rocket_cart
    k = jl("R=0 for _,t in pairs(game.train_manager.get_trains{surface=S}) do if #t.carriages<3 then for _,c in pairs(t.carriages) do c.order_deconstruction(F) R=R+1 end end end")
    if k: print("  wrecks lifted", k); run(1200)      # half trains hold a stop as well; the robots take them up
    if jl("R=0 for _,t in pairs(game.train_manager.get_trains{surface=S}) do if #t.carriages==3 then R=R+1 end end"):
        print("  mend trains", mend_trains()); print("  fuel", rocket_cart(10, 12))
    return jl("local n=0 for _,t in pairs(game.train_manager.get_trains{surface=S}) do if t.state==4 or t.state==3 then n=n+1 end end R=n")
def to_depot(group):
    """a train leaves the stop it blocks and waits in a depot"""
    return lua(f"for _,t in pairs(game.train_manager.get_trains{{surface=S}}) do local s=t.get_schedule() if s.group=='{group}' then local i=s.add_record{{station='Depot',temporary=true,index={{schedule_index=1}},wait_conditions={{{{type='time',ticks=300}}}}}} s.go_to_station(1) P(serpent.line(i),t.state) break end end")
def fuel_rule():
    """trains go for fuel only while the fuel stop is free (else the interrupt holds them where they stand, on a stop others need), and the depot rule works inside the fuel rule too"""
    return lua("""local n=0 for _,t in pairs(game.train_manager.get_trains{surface=S}) do local s=t.get_schedule() local I=s.get_interrupts() local ch=false
      for _,i in pairs(I) do if i.name=='fuel' then local has=false for _,c in pairs(i.conditions) do if c.type=='specific_destination_not_full' then has=true end end
        if not has then i.conditions[#i.conditions+1]={type='specific_destination_not_full',compare_type='and',station=i.targets[1].station} ch=true end elseif i.name=='wait' and not i.inside_interrupt then i.inside_interrupt=true ch=true end end
      if ch then s.set_interrupts(I) n=n+1 end end P(n)""")
def battery_two():
    """batteries hold back lasers, frames and with them yellow science: a second plant under the acid pipe, and the four beacons a raid took"""
    p = Plan("second battery maker")
    p.add("chemical-plant", 42, -11, 0, recipe="battery"); p.chest(40, -10, "requester-chest", req={"iron-plate": 100, "copper-plate": 100})
    p.ins(41, -10, E, "fast-inserter"); p.ins(45, -10, E, "fast-inserter"); p.add("storage-chest", 46, -10)
    for x, y in ((42, -17), (45, -17), (39, -18)): p.add("beacon", x-1, y-1)
    return p
def steel_train():
    """a new steel train on the stop `Oil goods` (143), which the robots reach, with rocket fuel, after a raid cut the old one in two at the blue works"""
    from s28_more_trains import train
    p = Plan("train Steel"); train(p, dict(c=143, side="n", end=8), "steel-plate", "Steel", "Home goods", group="Steel")
    for e in p.ents:
        for i in e.get("items", []): i["id"]["name"] = "rocket-fuel"; i["items"]["in_inventory"][0]["count"] = 10
    return p
def steel_train_go():
    print(go_group("Steel", "steel-plate"))
    return calls("Steel", [("Steel", {"steel-plate": 1500}, 90), ("Home goods", "empty", 40), ("Blue works goods", "empty", 30), ("West oil", "empty", 30)], "Steel")
from s32_robots_fuel import want
def purple_rails(n):
    """how many rails the two purple science pods ask for; 0 while the railway itself needs them"""
    for x, y in ((250, 4), (250, 28), (258, 16)): want(x, y, rail=n)
HOME_NORTH = [(76, -32), (88, -34), (98, -36), (108, -36), (118, -36), (130, -34), (142, -32), (60, -32), (44, -30), (30, -28)]
def home_north():
    """lasers along the north edge of the oil works and the battery maker: a raid took four refineries, 80 pipes and the roboport there (minute ~2990)"""
    from s38_home_steam import ring
    return ring(HOME_NORTH, "home north")
def without_fe2():
    """iron smelter 2 was razed for the fourth time (minute ~3060) and iron is plentiful: its trains serve the others, its ghosts go"""
    print(calls("Coal", [("Coal mine", "full", 120), ("Fe smelter", "empty", 60), ("Cu smelter", "empty", 60)]))
    print(calls("Coal 3", [("Coal mine", "full", 120), ("Steel works", "empty", 45), ("Fe smelter", "empty", 45)]))
    print(calls("Iron ore 2", [("Fe mine 2", "full", 120), ("Fe smelter", "empty", 60)]))
    return lua("local n=0 for _,e in pairs(S.find_entities_filtered{name='entity-ghost',area={{312,98},{366,145}}}) do if not e.ghost_type:find('rail') and e.ghost_type~='train-stop' then e.destroy() n=n+1 end end P(n)")
POD = {"N": ((57.5, .5), (59.5, .5), (57, 2), N), "W": ((54.5, 3.5), (54.5, 5.5), (56, 3), W), "E": ((60.5, 3.5), (60.5, 1.5), (58, 3), E)}
def remake(side, item, limit):
    """a machine of the pod at (57,3) makes something else. The hand that feeds it often still holds an ingredient of the old recipe and blocks it for good
    (rails left a stone in it, and twice nothing was made): it is taken up and set again"""
    from s32_robots_fuel import recipe
    m, h, (x, y), to = POD[side]; r = recipe(*m, item, *h, limit); run(150)
    held = lua(f"local e=S.find_entities_filtered{{position={{{x+.5},{y+.5}}},type='inserter'}}[1] if e and e.held_stack.valid_for_read and e.status~=1 then P(e.held_stack.name) e.order_deconstruction(F) else P('') end")
    if held:
        for i in range(8):
            run(120)
            if not jl(f"R=S.count_entities_filtered{{position={{{x+.5},{y+.5}}},type='inserter'}}"): break
        p = Plan("hand"); p.ins(x, y, to, "fast-inserter"); p.place(poles=False); run(300)
    return r, held
def oil_first():
    """`Oil works` belongs to the two crude trains and one coal train; the other coal trains keep to steel and iron"""
    print(calls("Coal 2", [("Coal mine", {"coal": 3000}, 120), ("Steel works", "empty", 60)]))
    print(calls("Coal 3", [("Coal mine", "full", 120), ("Steel works", "empty", 45), ("Fe smelter", "empty", 45)]))
    print(calls("Coal 4", [("Coal mine", "full", 120), ("Oil works", "empty", 40), ("Home steam", "empty", 60)]))
    print(calls("Crude", [("Crude oil", "full", 90), ("Oil works", "empty", 60)]))
def more_stone():
    """one drill dug all the stone (38 a minute), and rails for purple science wait for it: two pairs of drills with a storage chest between them"""
    p = Plan("more stone")
    for x, y in ((61, -17), (64, -8)):
        p.add("storage-chest", x, y); p.raw("electric-mining-drill", x-1.5, y+.5, E); p.raw("electric-mining-drill", x+2.5, y+.5, W)
    p.add("medium-electric-pole", 61, -15); return p
def purple_chest():
    """the requester chest of the purple pod at (258,16): lost in two raids"""
    p = Plan("purple chest"); p.chest(258, 16, "requester-chest", req={"rail": 60, "stone": 60, "stone-brick": 80, "steel-plate": 100, "advanced-circuit": 40, "iron-plate": 60, "iron-stick": 40, "electric-furnace": 4, "productivity-module": 4}); return p
BLUE_EAST = [(274, 2), (274, 14), (274, 26), (274, 38), (258, 38), (256, -8), (258, -30), (246, -46), (222, -50), (200, -50), (180, -50), (168, -42)]
def blue_east():
    """lasers round the blue works and the stop `Home goods`"""
    from s38_home_steam import ring
    return ring(BLUE_EAST, "blue east")
def oil_goods_train():
    """the plastic and sulfur train, lost in the raids of minute ~2990, on its own loading stop with rocket fuel or coal"""
    from s28_more_trains import train
    p = Plan("train Oil goods"); train(p, dict(c=143, side="n", end=8), "plastic-bar", "Oil goods", "Blue works goods", group="Oil goods"); return p
def oil_goods_go():
    print(go_group("Oil goods", "plastic-bar"))
    print(calls("Oil goods", [("Oil goods", {"plastic-bar": 2500}, 90), ("Blue works goods", "empty", 90)], "Oil goods"))
    return lua("for _,t in pairs(game.train_manager.get_trains{}) do if t.get_schedule().group=='Oil goods' then for _,c in pairs(t.cargo_wagons) do local i=c.get_inventory(defines.inventory.cargo_wagon) for k=1,#i do i.set_filter(k,k<=36 and 'plastic-bar' or 'sulfur') end end end end P('ok')")
def free_coal(least=1000):
    """coal for the robots' store: the fullest coal chest of the iron smelter is lifted, its coal goes into storage, and the chest is set again"""
    if stock("coal")["coal"] >= least: return "enough"
    C = jl("R={} for _,e in pairs(S.find_entities_filtered{type='container',area={{95,65},{180,95}}}) do local n=e.get_inventory(1).get_item_count('coal') if n>700 then R[#R+1]={e.name,e.position.x,e.position.y,n} end end")
    if not C: return "none"
    c = max(C, key=lambda v: v[3]); lua(f"for _,e in pairs(S.find_entities_filtered{{type='container',position={{{c[1]},{c[2]}}}}}) do e.order_deconstruction(F) end P(1)")
    for i in range(6):
        run(300)
        if not jl(f"R=S.count_entities_filtered{{type='container',position={{{c[1]},{c[2]}}}}}"): break
    p = Plan("chest"); p.raw(*c[:3]); p.place(poles=False); return c
def feed_low(low_rocket=4, low_coal=25):
    """robots bring 100 coal to every engine that runs low within their reach; an engine without fuel on the ring stops all trains"""
    return lua(f"""local n=0 for _,t in pairs(game.train_manager.get_trains{{surface=S}}) do for _,e in pairs(t.carriages) do if e.type=='locomotive' then local f=e.get_fuel_inventory()
      if f.get_item_count('coal')<{low_coal} and f.get_item_count('rocket-fuel')<{low_rocket} and #S.find_logistic_networks_by_construction_area(e.position,F)>0 then
      for _,q in pairs(S.find_entities_filtered{{name='item-request-proxy',position=e.position,radius=3}}) do q.destroy() end
      local L={{}} for i=1,#f do if not f[i].valid_for_read and #L<2 then L[#L+1]={{inventory=1,stack=i-1,count=50}} end end
      if #L>0 then S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='coal'}},items={{in_inventory=L}}}}}}}} n=n+1 end end end end end P(n)""")
def rails_first():
    """while a piece of railway is missing where the robots reach, purple science gets no rails"""
    n = jl("R=0 for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do if (e.ghost_type:find('rail') and not e.ghost_type:find('signal')) and #S.find_logistic_networks_by_construction_area(e.position,F)>0 then R=R+1 end end") or 0
    purple_rails(0 if n else 60); return n
def home_goods_stop():
    """the post of the stop `Home goods` was razed without leaving a ghost: every train for it said `no path`. The dead `Old Cu mine` stop gives a new one"""
    if jl("R=0 for _,s in pairs(game.train_manager.get_train_stops{surface=S}) do if s.backer_name=='Home goods' then R=1 end end"): return "stands"
    p = Plan("home goods stop"); p.raw("train-stop", 267, 9, 0, station="Home goods", manual_trains_limit=1); p.place(poles=False)
    if stock("train-stop")["train-stop"] < 1: lua("for _,e in pairs(S.find_entities_filtered{type='train-stop'}) do if e.backer_name=='Old Cu mine' then e.order_deconstruction(F) end end P(1)")
def west_crude():
    """the west refineries had no crude since the raids: one of the two crude trains calls there first"""
    return calls("Crude", [("Crude oil", "full", 90), ("West oil", "empty", 40), ("Oil works", "empty", 60)])
def train_here(group, item, load, unload, c=143, side="n", end=8):
    """a new train on a free stop inside the robots' reach; its engines ask for coal"""
    from s28_more_trains import train
    p = Plan("train "+group); train(p, dict(c=c, side=side, end=end), item, load, unload, group=group)
    for e in p.ents:
        for i in e.get("items", []): i["items"]["in_inventory"] = [{"inventory": 1, "stack": 0, "count": 50}, {"inventory": 1, "stack": 1, "count": 50}]
    return p
def brick_pod(x, y, furnace="steel-furnace", out="storage-chest"):
    """stone bricks for the electric furnaces of purple science: 17,900 had lain in store, and at minute ~3275 the last was gone. Four furnaces round a chest of stone and coal"""
    p = Plan("brick pod"); p.chest(x, y, "requester-chest", req={"stone": 200, "coal": 50})
    for (hx, hy, to), (fx, fy), (ox, oy), (cx, cy) in (((1, 0, E), (2, 0), (4, 0), (5, 0)), ((-1, 0, W), (-3, -1), (-4, 0), (-5, 0)), ((0, 1, S), (-1, 2), (0, 4), (0, 5)), ((0, -1, N), (0, -3), (0, -4), (0, -5))):
        p.ins(x+hx, y+hy, to, "fast-inserter"); p.add(furnace, x+fx, y+fy); p.ins(x+ox, y+oy, to, "fast-inserter"); p.add(out, x+cx, y+cy)
    p.add("medium-electric-pole", x+1, y+1); p.add("medium-electric-pole", x-1, y-1); return p
def iron_queue():
    """six trains shared the one platform left at `Iron`, and the steel furnaces starved: the west (32,000 iron in store) and the copper train of the blue works stop loading there"""
    print(calls("West plates", [("Copper", {"copper-plate": 3000}, 60), ("West metals", "empty", 45)]))
    print(calls("Copper to blue", [("Copper", {"copper-plate": 1000}, 30), ("Blue works metals", "empty", 90)]))
    return calls("Coal 3", [("Coal mine", "full", 120), ("Oil works", "empty", 35), ("Fe smelter", "empty", 45)])
def scavenge(at, spots, need, maxsec=60, r=.4):
    """in a blackout home's robots are grounded: the spidertron's own robots take chests and pipes apart, and what was in them lands in its trunk"""
    from spider import trunk
    go(at); T = "{"+",".join(f"{{{x},{y}}}" for x, y in spots)+"}"
    lua(f"for _,p in pairs({T}) do for _,e in pairs(S.find_entities_filtered{{position=p,radius={r},force=F}}) do if not e.type:find('robot') and not e.type:find('spider') then e.order_deconstruction(F) end end end P(1)")
    for i in range(maxsec//4):
        run(240); t = trunk()
        if all(t.get(k, 0) >= n for k, n in need.items()): break
    lua(f"for _,p in pairs({T}) do for _,e in pairs(S.find_entities_filtered{{position=p,radius={r},force=F}}) do if e.to_be_deconstructed() then e.cancel_deconstruction(F) end end end P(1)")
    return trunk()
