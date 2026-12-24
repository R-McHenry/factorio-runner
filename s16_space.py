"""Stage 16: a platform over home that makes space science round its hub, and the pad its packs come down to."""
from s15_silo import *
LEARN16 = ["inserter-capacity-bonus-2", "worker-robots-storage-1", "electric-energy-distribution-2", "braking-force-1", "braking-force-2", "logistic-system", "mining-productivity-2", "inserter-capacity-bonus-3", "research-speed-5", "worker-robots-speed-3", "effect-transmission", "automation-3", "laser-turret", "stronger-explosives-3"]
SILO = (64, -62); PAD = (160, -58)
def begin16(name):
    r, sp, w, g = begin15(name); r.agenda = list(LEARN16); r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study(); return r, sp, w, g
def frames(r):
    """Low density structure from the silo's belt into a chest: collectors, crushers and yellow packs want it."""
    S = Sheet2(); S.tile("fast-inserter", 69, -69, 8, use_filters=True, filters=[{"index": 1, "name": "low-density-structure", "quality": "normal", "comparator": "="}]); S.tile("passive-provider-chest", 69, -70, bar=10); r.lay(S, "a chest for the frames")
def pad(r): S = Sheet2(); S.tile("cargo-landing-pad", *PAD); r.lay(S, "the landing pad")
def battery(r):
    """The silo has its concrete, so its machine by the parts chest gives way to a battery plant: acid from the line to the space works."""
    r.decon(28, -33, 32, -32, ["pipe", "pipe-to-ground"]); r.decon(27, -32, 29, -30, ["assembling-machine-2"]); r.go(30 * SEC)
    S = Sheet2(); S.tile("chemical-plant", 27, -32, 0, recipe="battery"); no = power.taken(r, 20, -45, 65, -20); power.deep(S, no, (56, -27), (56, -34), (29, -34)); S.tile("pipe", 29, -33); r.lay(S, "a battery plant")
    r.say(r.lua("""local q=game.surfaces.nauvis.find_entities_filtered{name='requester-chest',position={24.5,-30.5},radius=.4}[1] local p=q.get_requester_point() while p.sections_count>0 do p.remove_section(1) end local s=p.add_section() for i,k in ipairs{{'iron-plate',60},{'copper-plate',60},{'electronic-circuit',40},{'engine-unit',10}} do s.set_slot(i,{value={type='item',name=k[1],quality='normal',comparator='='},min=k[2]}) end p.trash_not_requested=true rcon.print('parts chest asks for plates')"""))
def hangar2(r):
    """The same for carriers: what the benches make goes into the air by itself."""
    S = Sheet2(); S.tile("storage-chest", 9, 11); S.tile("inserter", 9, 10, 8); r.lay(S, "a hangar for the carriers"); r.go(60 * SEC)
    r.say(r.lua("local c=game.surfaces.nauvis.find_entities_filtered{name='storage-chest',position={9.5,11.5},radius=.4}[1] if c then c.storage_filter='logistic-robot' end rcon.print(tostring(c))"))
def crafted(r): return r.lua(f"local s=game.surfaces.nauvis.find_entities_filtered{{type='rocket-silo',position={{{SILO[0]}.5,{SILO[1]}.5}},radius=2}}[1] rcon.print(s.rocket_silo_status==defines.rocket_silo_status.rocket_ready and 1 or 0)") == "1"
def cargo(r): return r.js(f"local s=game.surfaces.nauvis.find_entities_filtered{{type='rocket-silo',position={{{SILO[0]}.5,{SILO[1]}.5}},radius=2}}[1] local o={{_=0}} local c=s.get_inventory(defines.inventory.rocket_silo_attached_cargo_unit) for _,q in pairs(c and c.get_contents() or {{}}) do o[q.name]=q.count end return o")
def aboard(r, load, limit=20 * MIN):
    """Robots bring a rocket its cargo, as a player orders it in the silo's window."""
    from fk.game import write as W
    for i, n in load.items():
        have = cargo(r).get(i, 0)
        if have < n: f = W.carry(r.g, SILO, i, n - have, "in", name="rocket-silo", inventory="rocket_silo_attached_cargo_unit").findings; [r.say("cargo", x.msg) for x in f]
    return r.wait(lambda: all(cargo(r).get(i, 0) >= n for i, n in load.items()), "cargo aboard", every=10 * SEC, limit=limit)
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
def orbit(r, sp, w, g):
    ring(r)
    for i, load in enumerate(LOADS):
        have = {k for k in r.js("local o={_=1} for n,x in pairs(game.forces.player.recipes) do if x.enabled then o[n]=1 end end return o")}
        w.want = {k: n for l in LOADS[i:] for k, n in l.items() if k in have or k == "inserter"}; w.want["space-platform-foundation"] = sum(l.get("space-platform-foundation", 0) for l in LOADS[i:]) ; w.want.pop("iron-plate", None); w.want.update({"construction-robot": 4, "logistic-robot": 4})
        w.until(lambda: crafted(r) and all(r.stock(k) >= n for k, n in load.items()), f"load {i + 1} and its rocket", limit=300 * MIN, hook=g.look); send(r, load); r.go(90 * SEC); rules(r); r.say("hub", hub(r)); r.save(f"s16c{i}")
def first(r, sp, w, g):
    frames(r); w.want = {"space-platform-starter-pack": 1, "cargo-landing-pad": 1}
    w.until(lambda: r.stock("space-platform-starter-pack") and r.stock("cargo-landing-pad"), "starter pack and pad", limit=240 * MIN, hook=g.look); pad(r); r.save("s16a")
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "s15c"; r, sp, w, g = begin16(a)
    if a == "s15c": first(r, sp, w, g); a = "s16a"
    if a in ("s16a", "s16b"): orbit(r, sp, w, g)
