"""Stage 16: a platform over home that makes space science round its hub, and the pad its packs come down to."""
from s15_silo import *
LEARN16 = ["inserter-capacity-bonus-2", "worker-robots-storage-1", "electric-energy-distribution-2", "braking-force-1", "braking-force-2", "logistic-system", "mining-productivity-2", "inserter-capacity-bonus-3", "research-speed-5", "worker-robots-speed-3", "effect-transmission", "automation-3", "laser-turret", "stronger-explosives-3"]
SILO = (64, -62); PAD = (160, -58)
def begin16(name):
    r, sp, w, g = begin15(name); r.agenda = list(LEARN16); r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study(); return r, sp, w, g
def frames(r):
    """Low density structure from the silo's belt into a chest: collectors, crushers and yellow packs want it."""
    S = Sheet2(); S.tile("fast-inserter", 70, -67, 0, use_filters=True, filters=[{"index": 1, "name": "low-density-structure", "quality": "normal", "comparator": "="}]); S.tile("passive-provider-chest", 70, -66, bar=10); r.lay(S, "a chest for the frames")          # at 69,-70 it stood half a tile outside the robots' reach, with 500 frames in it
def pad(r): S = Sheet2(); S.tile("cargo-landing-pad", *PAD); r.lay(S, "the landing pad")
def battery(r):
    """The silo has its concrete, so its machine by the parts chest gives way to a battery plant: acid from the line to the space works."""
    r.decon(28, -33, 32, -32, ["pipe", "pipe-to-ground"]); r.decon(27, -32, 29, -30, ["assembling-machine-2"]); r.go(30 * SEC)
    S = Sheet2(); S.tile("chemical-plant", 27, -32, 0, recipe="battery"); no = power.taken(r, 20, -45, 65, -20); power.deep(S, no, (56, -27), (56, -34), (29, -34)); S.tile("pipe", 29, -33); r.lay(S, "a battery plant")
    r.say(r.lua("""local q=game.surfaces.nauvis.find_entities_filtered{name='requester-chest',position={24.5,-30.5},radius=.4}[1] local p=q.get_requester_point() while p.sections_count>0 do p.remove_section(1) end local s=p.add_section() for i,k in ipairs{{'iron-plate',100},{'copper-plate',100},{'electronic-circuit',40},{'engine-unit',10}} do s.set_slot(i,{value={type='item',name=k[1],quality='normal',comparator='='},min=k[2]}) end p.trash_not_requested=true rcon.print('parts chest asks for plates')"""))
def red_tap(r):
    """Red circuits for the benches: a hand on the blue works' belt. And blue packs stop at 1,400, or they eat all the plastic."""
    S = Sheet2(); S.tile("fast-inserter", 110, -20, 0); S.tile("passive-provider-chest", 110, -19, bar=5); r.lay(S, "a tap for red circuits")
    r.say("blue packs end at", r.lua("local c=game.surfaces.nauvis.find_entities_filtered{name='passive-provider-chest',position={80.5,-11.5},radius=.4}[1] c.get_inventory(1).set_bar(8) rcon.print(c.get_inventory(1).get_item_count())"))
def green_tap(r):
    """Green circuits for the benches from the blue works' own machine, which stands idle once the blue packs are full."""
    S = Sheet2(); S.tile("fast-inserter", 97, -36, 8); S.tile("passive-provider-chest", 97, -37, bar=8); S.chain(MP, [(96, -32), (98, -36)]); r.lay(S, "a tap for green circuits")
def battery2(r):
    """A second plant on the other side of the same chest."""
    S = Sheet2(); S.tile("chemical-plant", 23, -35, 4, recipe="battery"); S.tile("inserter", 24, -32, 8); S.tile("inserter", 22, -34, 4); S.tile("passive-provider-chest", 21, -34)
    for p in ((28, -34), (27, -34), (26, -34), (26, -33)): S.tile("pipe", *p)
    r.lay(S, "a second battery plant")
def hangar2(r):
    """The same for carriers: what the benches make goes into the air by itself."""
    S = Sheet2(); S.tile("storage-chest", 9, 11); S.tile("inserter", 9, 10, 8); r.lay(S, "a hangar for the carriers"); r.go(60 * SEC)
    r.say(r.lua("local c=game.surfaces.nauvis.find_entities_filtered{name='storage-chest',position={9.5,11.5},radius=.4}[1] if c then c.storage_filter='logistic-robot' end rcon.print(tostring(c))"))
def go_to(r, train, stop, wait="empty"):
    """A temporary stop by hand, as a player clicks it on the map."""
    r.say("train", train, "to", stop, r.lua(f"for _,t in pairs(game.train_manager.get_trains{{}}) do if t.id=={train} then local s=t.get_schedule() local i=s.add_record{{station='{stop}',temporary=true,wait_conditions={{{{type='{wait}',compare_type='or'}}}}}} s.go_to_station(i) rcon.print(t.state) end end"))
def depot_yard():
    import net3; S = Sheet2(); s, N = net3.depots(); S.merge(s); return S
ROAD_D = [(375, y) for y in (66, 80, 96, 112, 128, 144, 160, 176, 192, 205)]
def busy(r, w, cond, why, limit, hook, every=20 * SEC):
    t0 = r.tick
    while not cond():
        if r.tick - t0 > limit: r.say("GAVE UP", why); return False
        hook(); r.study(); r.go(every)
    r.say("ok:", why); return True
def alarm(r, sp, w, g):
    """The guns of the northern posts were empty and the store had no round left: first what the spider carries, then rounds from both benches, repair packs, grey packs for laser turrets."""
    sp.unload(); g.last = 0; g.small(); r.say("guns ask", rounds(r, low=7, n=12, area=defence.HOME)); w.B.set(0, "firearm-magazine", 500, secs=90); w.B.set(101, "repair-pack", 60, secs=60); busy(r, w, lambda: r.stock("repair-pack") >= 30, "repair packs", 20 * MIN, g.small)
    w.B.set(101, "piercing-rounds-magazine", 700, secs=60); busy(r, w, lambda: r.stock("piercing-rounds-magazine") >= 250, "rounds in store", 40 * MIN, g.small); g.heal(); g.hunt(60)
    busy(r, w, lambda: r.stock("piercing-rounds-magazine") >= 500, "more rounds", 40 * MIN, g.small); r.save("s16b3a")
def again(r, sp, w, g):
    """From 36:59 once more, guns and nests first. (Three tries that went for orbit first ended with empty guns in the north and a lost smelter.)"""
    short_exit(r); r.lay(plastic_drop(), "Drop plastic"); go_to(r, 21, "Drop [item=plastic-bar]"); r.go(60 * SEC); limits(r)
    r.agenda = ["laser-turret", "physical-projectile-damage-4"] + [t for t in r.agenda if t != "laser-turret"]; g.last = 0; g.small(); r.say("guns ask", rounds(r, low=7, n=12, area=defence.HOME))
    w.B.set(101, "grenade", 80, secs=90); w.B.set(0, "stone-wall", 170, secs=60); sentry(r, sp, g)
    busy(r, w, lambda: r.stock("grenade") >= 78 and r.stock("stone-wall") >= 155, "grenades and walls", 30 * MIN, lambda: small(r, sp, g)); w.B.set(101, "military-science-pack", 160, secs=60); w.B.set(0, "repair-pack", 60, secs=60)
    busy(r, w, lambda: r.stock("military-science-pack") + r.in_labs("military-science-pack") >= 150, "150 grey packs", 40 * MIN, lambda: small(r, sp, g)); r.save("s16n0")
SENTRY = (100, -92)
def sentry(r, sp, g, n=650, at=SENTRY):
    """The spider as a guard: behind the northern post, in reach of the house's robots, its tubes fire at whatever comes within 36 tiles."""
    sp.walk((14, 4)); have = g.rockets(); sp.load({"rocket": max(0, min(n, r.stock("rocket") + have) - have + sp.trunk().get("rocket", 0))}, limit=6 * MIN); g.tubes(); sp.walk(at); r.say("the spider stands guard, rockets", g.rockets())
def small(r, sp, g):
    """The household round with the guard: fresh tubes, home to load when they run low."""
    g.small(); g.tubes()
    if g.rockets() < 120 and r.stock("rocket") > 200 or sp.hp() < 900: sentry(r, sp, g)
LASERS = [(100, -100), (80, -98), (128, -100), (92, 48), (118, 52), (70, 56), (12, 64), (36, 70), (-30, 64), (-52, 44), (166, 66), (190, 66), (18, -56), (60, -84), (-54, 4), (-30, -14), (148, 66), (60, 68), (240, 66), (176, -62), (-44, -40), (210, 66)]          # the north first, then the south: the two sides raids come from
def laser_post(r, x, y, n=6, port=False):
    """Six laser turrets in two rows with a pole between, joined to the nearest pole by a chain of medium ones."""
    no = power.taken(r, x - 40, y - 40, x + 40, y + 40); q = defence.near(no, x, y, w=8, h=6)
    if not q: return r.say("no ground for lasers at", x, y)
    cx, cy = q; S = Sheet2()
    if port: S.tile("roboport", cx, cy - 3); n = 0
    for i in range(n // 2): S.tile("laser-turret", cx - 3 + 2 * i, cy - 3); S.tile("laser-turret", cx - 3 + 2 * i, cy)
    for k in [c for e in S.e for c in tiles(*e)]: no.add(k)
    poles = r.js(f"local o={{}} for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{{type='electric-pole',force='player',position={{{cx},{cy}}},radius=60}}) do if p.electric_network_id==game.surfaces.nauvis.find_entities_filtered{{type='roboport',position={{8,8}},radius=2}}[1].electric_network_id then o[#o+1]={{p.position.x,p.position.y,p.name}} end end return o")
    if not poles: return r.say("no pole near", x, y)
    px, py, pn = min(poles, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2); at = (cx - 1, cy - 1); first_ = S.tile(MP, *at); no.add(at); last = first_; tx, ty = at
    while (tx + .5 - px) ** 2 + (ty + .5 - py) ** 2 > 81:
        c = [(a, b) for a in range(tx - 8, tx + 9) for b in range(ty - 8, ty + 9) if (a - tx) ** 2 + (b - ty) ** 2 <= 72 and (a, b) not in no]; a = min(c, key=lambda p: (p[0] + .5 - px) ** 2 + (p[1] + .5 - py) ** 2)
        if a == (tx, ty) or len(S.e) > 40: return r.say("no way for poles to", x, y)
        k = S.tile(MP, *a); S.wire(last, k); last = k; tx, ty = a; no.add(a)
    P = S.put(pn, px, py); S.wire(last, P); r.lay(S, f"{'a roboport' if port else 'lasers'} at {cx},{cy}"); return S
def lasers(r, sp, w, g, n=90):
    """Laser turrets as fast as the batteries come: six a post, the northern ones first. They need no carrier, and laser goes through a big biter's hide."""
    w.want = {"laser-turret": 12, "medium-electric-pole": 20, "piercing-rounds-magazine": 0}; busy(r, w, lambda: r.known("laser-turret"), "laser turrets learnt", 40 * MIN, lambda: (small(r, sp, g), w.step())); battery(r)
    todo = list(LASERS); t0 = r.tick
    while todo and r.tick - t0 < 240 * MIN:
        small(r, sp, g); w.step(); r.study()
        if r.stock("laser-turret") >= 6: S = laser_post(r, *todo.pop(0)); r.save("s16n1") if len(todo) % 4 == 0 else None
        if len(todo) == len(LASERS) - 4 and "construction-robot" not in w.want: w.want.update({"construction-robot": 6, "logistic-robot": 4})
        r.go(30 * SEC)
    r.save("s16n1")
def health(r, sp, w, g):
    """Repair packs before anything else, then the nests, then the four depots on the southern stub."""
    w.want = {"repair-pack": 60}; w.until(lambda: r.stock("repair-pack") >= 30, "repair packs", limit=60 * MIN, hook=g.small); g.hunt(90); r.save("s16b3"); parking(r, sp, w, g)
def parking(r, sp, w, g):
    S = depot_yard(); g.sites += [(375, 100), (375, 160)]; g.heal(2000); r.lay(S, "four more depots"); need = Counter(bill(S)); w.want = {k: n + 20 for k, n in need.items()}; w.until(lambda: not {k for k, n in need.items() if r.stock(k) < n}, "parts for the depots", limit=60 * MIN)
    crew(r, sp); sp.load(dict(need), limit=10 * MIN); sp.walk((404, 60)); sp.build(ROAD_D); r.say("lacking", lost(r, S)[:9]); sp.crew_in(); g.sheets["depots"] = depot_yard; g.road = g.road + ROAD_D; g.__dict__.pop("_d", None); r.save("s16b4")
def crafted(r): return r.lua(f"local s=game.surfaces.nauvis.find_entities_filtered{{type='rocket-silo',position={{{SILO[0]}.5,{SILO[1]}.5}},radius=2}}[1] rcon.print(s.rocket_silo_status==defines.rocket_silo_status.rocket_ready and 1 or 0)") == "1"
def cargo(r): return r.js(f"local s=game.surfaces.nauvis.find_entities_filtered{{type='rocket-silo',position={{{SILO[0]}.5,{SILO[1]}.5}},radius=2}}[1] local o={{_=0}} local c=s.get_inventory(defines.inventory.rocket_silo_attached_cargo_unit) for _,q in pairs(c and c.get_contents() or {{}}) do o[q.name]=q.count end return o")
def aboard(r, load, limit=20 * MIN):
    """Robots bring a rocket its cargo, as a player orders it in the silo's window."""
    from fk.game import write as W
    for i, n in load.items():                              # one thing after another: a second order to the same silo takes the first one's place (55:33: only the last item was aboard)
        for _ in range(3):
            have = cargo(r).get(i, 0)
            if have >= n: break
            f = W.carry(r.g, SILO, i, n - have, "in", name="rocket-silo", inventory="rocket_silo_attached_cargo_unit").findings; [r.say("cargo", x.msg) for x in f]
            r.wait(lambda: cargo(r).get(i, 0) >= n, f"{n} {i} aboard", every=5 * SEC, limit=limit // 5)
    return all(cargo(r).get(i, 0) >= n for i, n in load.items())
def plat(r, cmd, **kv):
    """The toolkit's own platform.lua: list, state, create, launch."""
    import fk; kv = ",".join(f"['{k}']='{v}'" for k, v in kv.items()); return json.loads(r.lua(f"local ARGS={{words={{'{cmd}'}},kv={{{kv}}}}}\n" + open(os.path.join(os.path.dirname(fk.__file__), "library", "platform.lua")).read()))
def found(r, name="Ring"):
    """The platform: asked for, its starter pack put into the rocket, launched."""
    r.say(plat(r, "create", name=name)); aboard(r, {"space-platform-starter-pack": 1}); a = plat(r, "launch", name=name, x=SILO[0] + .5, y=SILO[1] + .5); r.say(a); r.save("s16b"); return a
# ---- the platform: everything hangs on the hub, so there is no belt: hands take from it and give back to it. Hub tiles -4..3, a ring of one tile round it.
RING = [("crusher", -4, -7, 3, 2, 4, "carbonic-asteroid-crushing"), ("crusher", 0, -7, 3, 2, 4, "oxide-asteroid-crushing"), ("assembling-machine-2", -8, -2, 3, 3, 0, "space-science-pack"),
        ("asteroid-collector", -4, 5, 3, 3, 8, "carbonic-asteroid-chunk"), ("asteroid-collector", 1, 5, 3, 3, 8, "oxide-asteroid-chunk")] + [("solar-panel", x, y, 3, 3, 0, None) for x, y in ((5, -5), (5, -2), (5, 1), (8, -5), (8, -2))]
# a hand is named by where it picks; the condition reads the hub
HANDS = [(-4, -5, 8, "carbon", 200), (-2, -5, 0, None, 0), (0, -5, 8, "ice", 200), (2, -5, 0, None, 0), (-5, -2, 4, None, 0), (-5, 0, 12, None, 0), (-3, 4, 8, "carbonic-asteroid-chunk", 6), (2, 4, 8, "oxide-asteroid-chunk", 6)]
LOADS = [{"space-platform-foundation": 50}, {"asteroid-collector": 2, "crusher": 2, "space-platform-foundation": 24, "inserter": 6}, {"solar-panel": 5, "assembling-machine-2": 1, "inserter": 4, "iron-plate": 200, "space-platform-foundation": 20}]
def ring(r):
    """The drawing goes down as ghosts, foundation first: the hub builds each as its cargo arrives."""
    tiles_ = {(x0 + i, y0 + j) for n, x0, y0, w, h, *_ in RING for i in range(w) for j in range(h)}
    code = "local p for _,q in pairs(game.forces.player.platforms) do p=q end local S=p.surface local n=0 local function tile(x,y) if S.get_tile(x,y).name~='space-platform-foundation' and S.count_entities_filtered{name='tile-ghost',position={x+.5,y+.5},radius=.3}==0 then S.create_entity{name='tile-ghost',inner_name='space-platform-foundation',position={x+.5,y+.5},force='player'} n=n+1 end end "
    code += " ".join(f"tile({x},{y})" for x, y in sorted(tiles_)) + " local function put(a) local e=S.create_entity(a) return e end "
    for n, x, y, w, h, d, k in RING:
        if n == "asteroid-collector": extra = ""
        else: extra = f"if g and '{k}'~='None' then g.set_recipe('{k}') end"
        code += f"do local g=put{{name='entity-ghost',inner_name='{n}',position={{{x + w / 2},{y + h / 2}}},direction={d},force='player'}} {extra} end "
    code += " ".join(f"put{{name='entity-ghost',inner_name='inserter',position={{{x + .5},{y + .5}}},direction={d},force='player'}}" for x, y, d, *_ in HANDS)
    r.say("the ring is drawn", r.lua(code + " rcon.print(n..' tiles '..S.count_entities_filtered{name='entity-ghost'}..' things')"))
def rules(r):
    """Filters on the collectors, and the hub's contents by red wire on the hands that must know when to stop."""
    code = "local p for _,q in pairs(game.forces.player.platforms) do p=q end local S=p.surface local h=p.hub local n=0 h.get_or_create_control_behavior().read_contents=true "
    for x, y, d, k, m in HANDS:
        if k: code += f"do local e=S.find_entities_filtered{{name='inserter',position={{{x + .5},{y + .5}}},radius=.3}}[1] if e then e.get_wire_connector(defines.wire_connector_id.circuit_red,true).connect_to(h.get_wire_connector(defines.wire_connector_id.circuit_red,true)) local c=e.get_or_create_control_behavior() c.circuit_enable_disable=true c.circuit_condition={{first_signal={{type='item',name='{k}'}},comparator='<',constant={m}}} n=n+1 end end "
    for n, x, y, w, h, d, k in RING:
        if n == "asteroid-collector": code += f"do local e=S.find_entities_filtered{{name='{n}',position={{{x + w / 2},{y + h / 2}}},radius=.5}}[1] if e then e.set_filter(1,'{k}') n=n+1 end end "
    r.say("rules set", r.lua(code + " rcon.print(n)"))
def send(r, load, name="Ring"):
    """One rocket with a mixed load, as a player fills it in the silo's window and sends it to the platform."""
    r.wait(lambda: crafted(r), "a rocket", every=20 * SEC, limit=240 * MIN)
    if not aboard(r, load): r.say("aboard only", cargo(r))
    r.say("launch", cargo(r), r.lua(f"local s=game.surfaces.nauvis.find_entities_filtered{{type='rocket-silo',position={{{SILO[0]}.5,{SILO[1]}.5}},radius=2}}[1] local p for _,q in pairs(game.forces.player.platforms) do if q.name=='{name}' then p=q end end rcon.print(tostring(s.launch_rocket({{type=defines.cargo_destination.station,station=p.hub}})))"))
def hub(r): return r.js("local p for _,q in pairs(game.forces.player.platforms) do p=q end local o={_=0} for _,q in pairs(p.hub.get_inventory(defines.inventory.hub_main).get_contents()) do o[q.name]=q.count end for _,e in pairs(p.surface.find_entities_filtered{name='entity-ghost'}) do o._=o._+1 end return o")
def orbit(r, sp, w, g, start=0):
    if start == 0 and hub(r)['_'] == 0: ring(r)
    for i, load in list(enumerate(LOADS))[start:]:
        have = {k for k in r.js("local o={_=1} for n,x in pairs(game.forces.player.recipes) do if x.enabled then o[n]=1 end end return o")}
        w.want = {k: n for l in LOADS[i:] for k, n in l.items() if k in have or k == "inserter"}; w.want["space-platform-foundation"] = sum(l.get("space-platform-foundation", 0) for l in LOADS[i:]) ; w.want.pop("iron-plate", None); w.want.update({"construction-robot": 4, "logistic-robot": 4})
        w.until(lambda: crafted(r) and all(r.stock(k) >= n for k, n in load.items()), f"load {i + 1} and its rocket", limit=300 * MIN, hook=g.look); send(r, load); r.go(90 * SEC); rules(r); r.say("hub", hub(r)); r.save(f"s16c{i}")
def first(r, sp, w, g):
    frames(r); w.want = {"space-platform-starter-pack": 1, "cargo-landing-pad": 1}
    w.until(lambda: r.stock("space-platform-starter-pack") and r.stock("cargo-landing-pad"), "starter pack and pad", limit=240 * MIN, hook=g.look); pad(r); r.save("s16a")
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "s15c"; r, sp, w, g = begin16(a)
    if a == "s15c": first(r, sp, w, g); a = "s16a"
    if a == "s15c1": again(r, sp, w, g); a = "s16n0"
    if a == "s16n0": lasers(r, sp, w, g); a = "s16n1"
    if a == "s16b2": go_to(r, 33, "Fuel", "inactivity") if len(sys.argv) > 2 else None; alarm(r, sp, w, g); a = "s16b3a"
    if a == "s16b3b": health(r, sp, w, g); a = "s16b4"
    if a == "s16b3": parking(r, sp, w, g); a = "s16b4"
    if a in ("s16b4", "s16c0", "s16c1"): g.sheets["depots"] = depot_yard; g.road = g.road + ROAD_D; g.sites += [(375, 100), (375, 160)]; orbit(r, sp, w, g, {"s16c0": 1, "s16c1": 2}.get(a, 0))
