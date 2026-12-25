"""Stage 32: construction robots again, and the spider as a fuel cart.
After the raids only 2 construction robots were left at home, so every item request (coal into engines, coal into the
fuel stop's chests, ammunition, modules) stood still and the trains queued at the fuel stop."""
from s31_east_iron import *
from care import *
def hungry(low=20, *groups):
    """engines short of fuel: x, y"""
    return jl(f"R={{}} for _,t in pairs(game.train_manager.get_trains{{}}) do if t.speed==0 then for _,l in pairs(t.carriages) do if l.type=='locomotive' and l.get_fuel_inventory().get_item_count('coal')<{low} and l.get_fuel_inventory().get_item_count('rocket-fuel')<3 then R[#R+1]={{l.position.x,l.position.y}} end end end end") or []
def fuel_cart(low=20, n=60):
    """the spider goes round every standing engine short of coal; its own robots fill them"""
    L = [tuple(v) for v in hungry(low)]
    if not L: return 0
    x, y = pos()[:2]; way = []
    while L:
        b = min(L, key=lambda v: (v[0]-x)**2+(v[1]-y)**2); L.remove(b); way.append(b); x, y = b
    stockup({"coal": min(800, 60*len(way)+50), "repair-pack": 50, "explosive-rocket": 600}, maxmin=1)
    for x, y in way:
        go((x+4, y))
        lua(f"for _,e in pairs(S.find_entities_filtered{{name='locomotive',position={{{x},{y}}},radius=30}}) do local i=e.get_fuel_inventory() if i.get_item_count('coal')<{low} then for _,q in pairs(S.find_entities_filtered{{name='item-request-proxy',position=e.position,radius=3}}) do q.destroy() end local slot for j=1,#i do if not slot and not i[j].valid_for_read then slot=j-1 end end if slot then S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='coal'}},items={{in_inventory={{{{inventory=defines.inventory.fuel,stack=slot,count={n}}}}}}}}}}}}} end end end P(1)"); run(420)
    return len(way)
def new_robots(n=8):
    """construction robots into every home roboport, by the spider's robots or the home ones"""
    return jl("R={} for _,e in pairs(S.find_entities_filtered{name='roboport'}) do local i=e.get_inventory(defines.inventory.roboport_robot) R[#R+1]={e.position.x,e.position.y,i.get_item_count('construction-robot'),i.get_item_count('logistic-robot')} end")
def port_feed():
    """a requester chest and a hand push new construction robots into the home roboport (40,30) and the one at (134,30)"""
    p = Plan("robot feed")
    p.chest(43, 29, "requester-chest", req={"construction-robot": 10}); p.ins(42, 29, W, "fast-inserter")
    return p
def want(x, y, **items):
    """changes how many of an item the requester chest on tile x,y asks for"""
    t = "{"+",".join(f"['{k.replace('_', '-')}']={v}" for k, v in items.items())+"}"
    return lua(f"local T={t} local e=S.find_entities_filtered{{name='requester-chest',position={{{x+.5},{y+.5}}},radius=.6}}[1] local c=e.get_logistic_sections().get_section(1) for i=1,c.filters_count do local s=c.get_slot(i) if s.value and T[s.value.name] then c.set_slot(i,{{value=s.value,min=T[s.value.name]}}) end end P('ok')")
STORE = ['steel-plate','rail','iron-stick','train-stop','electric-mining-drill','steel-furnace','fast-inserter','medium-electric-pole','big-electric-pole','rail-signal','transport-belt','iron-chest','steel-chest','laser-turret','gun-turret','explosive-rocket','explosives','piercing-rounds-magazine','plastic-bar','construction-robot','logistic-robot','coal','iron-plate','copper-plate','repair-pack']
def stock(*names):
    q = "{"+",".join(f"'{i}'" for i in (names or STORE))+"}"
    return jl(f"local n for _,k in pairs(F.logistic_networks.nauvis) do if not n or #k.cells>#n.cells then n=k end end R={{}} for _,i in pairs({q}) do R[i]=n.get_item_count(i) end")
def link31():
    """the poles that tie the new smelter and the two drill rows to the big line"""
    p = Plan("links 31"); p.add("big-electric-pole", 357, 62); p.add("big-electric-pole", 524, -67)
    p.add("medium-electric-pole", 525, -72); p.add("medium-electric-pole", 525, -60); return p
def coal_east():
    """the coal train goes on from the two old smelters to the new one"""
    return calls("Coal", [("Coal mine", "full", 120), ("Fe smelter", "empty", 60), ("Cu smelter", "empty", 60), ("Fe smelter 2", "empty", 60)])
def mine2_bars(slots=8):
    """the first chests at the new mine must not swallow all the ore"""
    return lua(f"for _,e in pairs(S.find_entities_filtered{{type='container',area={{{{440,-60}},{{455,-35}}}}}}) do e.get_inventory(1).set_bar({slots}+1) end P('bars')")
def mine2_mid():
    """poles between the two inner drill rows, which the outer poles do not reach"""
    p = Plan("mine 2 mid"); [p.add("medium-electric-pole", x, -68) for x in (528, 535, 542, 549, 556)]; return p
def recipe(x, y, name, hx, hy, limit):
    """a robot pod's machine makes something else; its hand out keeps `limit` in stock"""
    return lua(f"local m=S.find_entities_filtered{{type='assembling-machine',position={{{x},{y}}},radius=.6}}[1] m.set_recipe('{name}') local b=S.find_entities_filtered{{type='inserter',position={{{hx},{hy}}},radius=.4}}[1].get_or_create_control_behavior() b.connect_to_logistic_network=true b.logistic_condition={{comparator='<',constant={limit},first_signal={{type='item',name='{name}'}}}} P(m.get_recipe().name)")
def redgreen_copper():
    """red science had no copper: its train now takes iron and copper, half the slots each"""
    print(calls("Iron to red-green", [("Iron", {"iron-plate": 1500}, 25), ("Copper", {"copper-plate": 3000}, 90), ("Red-green works", "empty", 60)], "Copper"))
    return lua("for _,t in pairs(game.train_manager.get_trains{}) do if t.get_schedule().group=='Iron to red-green' then for _,c in pairs(t.cargo_wagons) do local i=c.get_inventory(defines.inventory.cargo_wagon) local n=0 for k=1,#i do local it=k<=12 and 'iron-plate' or 'copper-plate' if not i.set_filter(k,it) then n=n+1 end end P('kept',n) end end end")
def rates(q=('automation-science-pack','logistic-science-pack','chemical-science-pack','space-science-pack','production-science-pack','utility-science-pack'), how='one_minute'):
    t="{"+",".join(f"'{i}'" for i in q)+"}"
    return jl(f"R={{}} for _,i in pairs({t}) do R[i:sub(1,5)]=math.floor(F.get_item_production_statistics(S).get_flow_count{{name=i,category='output',precision_index=defines.flow_precision_index.{how}}}*10)/10 end R.p=F.research_progress")
def grid_add(name="energy-shield-equipment", spots=((0,4),(2,4),(4,4),(6,4),(8,4))):
    """orders more equipment into the spidertron's grid as ghosts; robots bring it"""
    return lua(SP+"local n=0 "+" ".join(f"if s.grid.put{{name='{name}',position={{{x},{y}}},ghost=true}} then n=n+1 end" for x, y in spots)+" P('ghosts',n)")
def retreat(home=(36, 26)):
    """walks off at once, launchers on, without waiting for robots; the launchers go quiet near home"""
    from spider import detour
    p0 = pos()[:2]; W_ = [c for c in detour(p0, home) if tuple(c) != tuple(home)]+[home]
    fire(True); lua(SP+"s.autopilot_destination=nil "+" ".join(f"s.add_autopilot_destination({{{x:.0f},{y:.0f}}})" for x, y in W_))
    for i in range(240):
        run(60); x, y, k = pos()
        if -30 < x < 100 and -30 < y < 60: fire(False)
        if k == 0: break
import war, s30_more_ore
def siege(nx, ny, sx, sy, r=30, keep_off=33, low=2000, maxmin=3, spare=6):
    """as war.siege, but looks every second, and leaves early: a spidertron at 2000 health is 1000 from dead with 40 biters on it.
    While many biters are near and its shields are down it walks back the way it came and shoots them first"""
    if math.hypot(pos()[0]-nx, pos()[1]-ny) > 110: go((round(sx), round(sy)))      # there by a way that keeps off other nests
    fire(True); k = 0; t0 = tick(); last = None; still = 0
    while tick()-t0 < maxmin*3600:
        N = nests(nx-r, ny-r, nx+r, ny+r); h, a, x, y = arms_left(); U = len(units(x-22, y-22, x+22, y+22))
        if k % 30 == 0 or not N: print(f"  [{tick()/3600:.1f}m] siege {nx},{ny}: buildings {len(N)} health {h} rockets {a} at {x},{y} close {U}")
        if not N: return True
        if h < low or a <= spare: print(f"  falls back at health {h}, rockets {a}"); retreat(); return False
        d, bx, by = min((math.hypot(b-x, c-y), b, c) for _, b, c in N)
        if U > 10 and d < 95:
            L = math.hypot(sx-nx, sy-ny) or 1; lua(SP+f"s.autopilot_destination={{{x+(sx-nx)/L*14:.0f},{y+(sy-ny)/L*14:.0f}}}")
        elif d > keep_off+2 or d < keep_off-5:
            L = math.hypot(x-bx, y-by) or 1; lua(SP+f"s.autopilot_destination={{{bx+(x-bx)/L*keep_off:.0f},{by+(y-by)/L*keep_off:.0f}}}")
        run(60); k += 1
    print("  time over"); retreat(); return False
war.siege = s30_more_ore.siege = siege
def also(x, y, **items):
    """adds items to what the requester chest on tile x,y asks for"""
    t = "{"+",".join(f"['{k.replace('_', '-')}']={v}" for k, v in items.items())+"}"
    return lua(f"local T={t} local e=S.find_entities_filtered{{name='requester-chest',position={{{x+.5},{y+.5}}},radius=.6}}[1] local c=e.get_logistic_sections().get_section(1) for n,k in pairs(T) do c.set_slot(c.filters_count+1,{{value={{type='item',name=n,quality='normal',comparator='='}},min=k}}) end P('asks',c.filters_count)")
def steam_north(rows=5):
    """five more boilers and ten engines on the east side, north of the first row: the coal belt dives under the water pipe"""
    p = Plan("steam north"); X = 402
    p.ug(X, -202, X, -204); p.belt([(X, -205), (X, -206-3*(rows-1))], "fast-transport-belt")
    for r in range(rows):
        y = -206-3*r
        p.ins(X+1, y+1, E); p.add("boiler", X+2, y, E); p.add("steam-engine", X+4, y, E); p.add("steam-engine", X+9, y, E)
        if r % 2 == 0: poles(p, [(X+1, y+2), (X+14, y+2)])
    return p
G31 = [(566, -80), (566, -70), (566, -58), (548, -85), (534, -85), (548, -52), (534, -52), (334, 128), (372, 128)]
L31 = [(561, -81), (561, -70), (561, -55), (543, -82), (543, -55)]
def guard31():
    """guns and lasers round the new mine; the smelter's south side gets two guns"""
    a = post(G31, 10, "guns 31", ammo="piercing-rounds-magazine"); b = laser_posts(L31, "lasers 31"); b.place(); return count(a), count(b)
import s25_high_science
s25_high_science.packs.__defaults__ = (40, (170, -50, 200, -20), s25_high_science.PACKS)      # the labs are fed by robots only when my rounds call them: 8 packs a lab last a quarter of a minute's work
def mendbox(b, *pts, extra={}, stay=14, maxmin=.8):
    W=wants(b); print("wants",W)
    if not W: return
    stockup({**{k:v+3 for k,v in W.items()},**extra,"explosive-rocket":600,"repair-pack":50,"construction-robot":20},maxmin=maxmin)
    build(*pts,stay=stay); print("left",wants(b),f"{tick()/3600:.1f}",arms_left(),raiders())
def faster_ghosts(b):
    """belt ghosts in a box become fast belt ghosts, when plain belts are out of stock"""
    return lua(f"local n=0 for _,e in pairs(S.find_entities_filtered{{name='entity-ghost',area={{{{{b[0]},{b[1]}}},{{{b[2]},{b[3]}}}}}}}) do if e.ghost_name=='transport-belt' then local p,d=e.position,e.direction e.destroy() S.create_entity{{name='entity-ghost',inner_name='fast-transport-belt',position=p,direction=d,force=F}} n=n+1 end end P('belts',n)")
def early_fuel(n=12):
    """trains go for coal at under n pieces, not at under 3: one that ran dry on the ring at min 2188 held up every other"""
    return lua(f"local k=0 local seen={{}} for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() if not seen[s.group] then seen[s.group]=true local L=s.get_interrupts() local ch=false for _,i in pairs(L) do if i.name=='fuel' then for _,c in pairs(i.conditions) do if c.condition and c.condition.constant and c.condition.first_signal and c.condition.first_signal.name=='coal' then c.condition.constant={n} ch=true end end end end if ch then s.set_interrupts(L) k=k+1 end end end P('groups',k)")
def west_iron(iron=26):
    """the west had 32,000 copper and no iron at all: every machine there stood still. Its train takes mostly iron now"""
    print(calls("West plates", [("Iron", {"iron-plate": 3000}, 60), ("Copper", {"copper-plate": 500}, 20), ("West metals", "empty", 45)], "Iron"))
    return lua(f"local n=0 for _,t in pairs(game.train_manager.get_trains{{}}) do if t.get_schedule().group=='West plates' then for _,c in pairs(t.cargo_wagons) do local i=c.get_inventory(defines.inventory.cargo_wagon) for k=1,#i do local cur=i[k].valid_for_read and i[k].name if not cur or cur=='coal' then if i.set_filter(k,k<={iron} and 'iron-plate' or 'copper-plate') then n=n+1 end end end end end end P('slots',n)")
def pod48():
    """the chest of the pod at (48,12) had been taken down for its contents; it feeds speed modules, big poles and engines now"""
    p = Plan("pod 48"); p.chest(48, 12, "requester-chest", req={"advanced-circuit": 10, "electronic-circuit": 30, "steel-plate": 60, "copper-plate": 20, "iron-stick": 30, "engine-unit": 40}); return p
