"""The ship: one thruster, one chemical plant, one crusher, one collector, one gun, one tank (water). Both machines are switched by circuit.
Plant: a recipe with one product offers it at both of its output ports. Left port: a pump that takes fuel only. Right port: a pump whose filter is set by circuit, water while ice is melted and else oxidizer (a pump only switched off still drinks what stands at its door); behind it a short pipe that water
(to the tank) and oxidizer (to the thruster) share. Oxidizer may stand still there only while the tank holds water enough to fill the fuel side, so nothing can lock."""
import itertools
from space import *
KINDS = {"iron-ore": ("metallic-asteroid-chunk", "metallic-asteroid-crushing"), "carbon": CHUNK["carbon"], "ice": CHUNK["ice"]}
R_ = lambda n: dict(name=n, type="recipe")
def ship(panels=6, keep=100, chunks=20, speed=20, beat=0):
    """beat: the oxidizer pump lets one tick through (20 units) every `beat` ticks: an even speed. 0: the old throttle by speed, which swung between 0 and 50"""
    b = BP(); B = Brain(b)
    # bow: gun, crusher, collector
    E(b, "gun-turret", -1, -7, w=2, h=2); E(b, "inserter", -1, -5, 8, use_filters=True, filters=[dict(index=i+1, name=n, quality="normal", comparator="=") for i, n in enumerate(("piercing-rounds-magazine", "firearm-magazine"))])      # filtered: when the gun was shot away, this hand threw the hub overboard, the spidertron first (189h, replayed)
    cr = E(b, "crusher", -5, -7, 4, w=3, h=2, control_behavior=dict(set_recipe=True)); i1 = E(b, "inserter", -4, -5, 8, use_filters=True, control_behavior=dict(circuit_set_filters=True)); E(b, "inserter", -3, -5, 0)
    co = E(b, "asteroid-collector", 2, -8, 0, w=3, h=3, control_behavior=dict(circuit_set_filters=True)); i2 = E(b, "inserter", 3, -5, 0, use_filters=True, control_behavior=dict(circuit_set_filters=True))
    # stern: plant, its ports, tank, thruster
    E(b, "inserter", 0, 4, 0); E(b, "inserter", -1, 4, 8)      # the second takes out what a change of recipe leaves inside: a machine with a leftover takes no new recipe
    pl = E(b, "chemical-plant", -1, 5, w=3, h=3, control_behavior=dict(set_recipe=True)); tk = E(b, "storage-tank", 3, 5, 4, w=3, h=3)
    pipes(b, [(2, 7), (2, 4), (1, 4)]); b.add("pump", -.5, 9, 8, fluid_filter="thruster-fuel"); pipes(b, [(-1, 10), (-4, 10), (-4, 11)])
    p2 = b.add("pump", 1.5, 9, 8, control_behavior=dict(set_filter=True)); pipes(b, [(1, 10), (3, 10)])
    # the oxidizer pump is the throttle: it runs while the hub reads less speed than set
    b.add("pump", 3.5, 9, 0, fluid_filter="water"); p3 = b.add("pump", 5, 10.5, 4, fluid_filter="thruster-oxidizer", control_behavior=dict(circuit_enabled=True, circuit_condition=dict(first_signal=sig("signal-S"), comparator="<", constant=speed))); pipes(b, [(6, 10), (6, 11)]); E(b, "pipe-to-ground", 5, 11, 4); E(b, "pipe-to-ground", 1, 11, 12)
    E(b, "thruster", -3, 11, w=4, h=5)
    # crusher: a turn of twenty seconds for each chunk, need or not; its hand picks only in the first twelve of them, and only what is short, so nothing is left in the hand at a change
    order = list(KINDS); X = -11; T = 1200; turn = lambda k, d: [cond("signal-T", ">", k*T, G), cond("signal-T", "<=", k*T+d, G)]
    lows = [B.dec(X+k, 5, turn(k, T), [out(R_(KINDS[i][1]), 1)]) for k, i in enumerate(order)]; hands = [B.dec(X+3+k, 5, turn(k, 720)+[cond(i, "<", keep, R)], [out(KINDS[i][0], 1)]) for k, i in enumerate(order)]
    f = [B.dec(X+6+k, 5, [cond(KINDS[i][0], "<", chunks, R)], [out(KINDS[i][0], 1)]) for k, i in enumerate(order)]; allc = lows+hands+f
    for a, c in zip(allc, allc[1:]): b.wire(a, 1, c, 1)
    for part in (lows+hands, f):
        for a, c in zip(part, part[1:]): b.wire(a, 4 if part is f else 3, c, 4 if part is f else 3)
    for a, c in zip(lows+hands, (lows+hands)[1:]): b.wire(a, 2, c, 2)
    pw = E(b, "medium-electric-pole", -5, 2); pn = E(b, "medium-electric-pole", -2, -6); ps = E(b, "medium-electric-pole", -2, 5); pe = E(b, "medium-electric-pole", 4, 3); pq = E(b, "medium-electric-pole", 1, -6); pz = E(b, "medium-electric-pole", 7, 9); pk = E(b, "medium-electric-pole", -7, 7)
    for u, w in ((pw, pn), (pw, ps), (ps, pe), (pn, pq), (pe, pz), (pw, pk)): b.wire(u, 5, w, 5)
    # red: recipes of the crusher (outputs of all three); green: the filters
    b.wire(hands[2], 3, pw, 1)
    b.wire(pw, 1, pn, 1); b.wire(pn, 1, cr, 1); b.wire(cr, 1, i1, 1); b.wire(f[0], 4, pw, 2); b.wire(pw, 2, pn, 2); b.wire(pn, 2, pq, 2); b.wire(pq, 2, i2, 2); b.wire(i2, 2, co, 2)
    # plant: water first, then fuel and oxidizer in turns of eight seconds
    clk = B.dec(-7, 8, [cond("signal-C", "<", 960, G)], [out("signal-C")]); one = E(b, "constant-combinator", -8, 8, control_behavior=constant([("signal-C", 1), ("signal-T", 1)])); b.wire(one, 2, clk, 2); b.wire(clk, 4, clk, 2)
    ck2 = B.dec(-9, 8, [cond("signal-T", "<", 3*T, G)], [out("signal-T")]); b.wire(ck2, 4, ck2, 2); b.wire(one, 2, ck2, 2); b.wire(ck2, 2, lows[0], 2)
    w1 = B.dec(-6, 8, [cond("water", "<", 300, R), cond("ice", ">", 0, R), cond("water", "<", 2000, R, kind="or"), cond("ice", ">", 0, R), cond(R_("ice-melting"), ">", 0, R)], [out(R_("ice-melting"), 1)])
    w2 = B.dec(-5, 8, [cond("water", ">=", 200, R), cond("signal-C", "<=", 480, G), cond("carbon", ">", 1, R), cond(R_("ice-melting"), "=", 0, R)], [out(R_("thruster-fuel"), 1)])
    w3 = B.dec(-3, 7, [cond("water", ">=", 200, R), cond("signal-C", ">", 480, G), cond("iron-ore", ">", 1, R), cond(R_("ice-melting"), "=", 0, R)], [out(R_("thruster-oxidizer"), 1)])
    b.wire(clk, 4, w2, 2); b.wire(w2, 2, w3, 2); b.wire(w1, 1, w2, 1); b.wire(w2, 1, w3, 1); b.wire(w3, 1, ps, 1); b.wire(ps, 1, tk, 1); b.wire(tk, 1, p3, 1); b.wire(f[2], 1, ps, 1)
    b.wire(w1, 4, w2, 4); b.wire(w2, 4, w3, 4); b.wire(w3, 4, pl, 2); v = B.dec(0, 8, [cond(R_("ice-melting"), ">", 0, G)], [out("water", 1)])
    v2 = B.dec(2, 8, [cond(R_("ice-melting"), "=", 0, G)], [out("thruster-oxidizer", 1)]); b.wire(pl, 2, v, 2); b.wire(v, 2, v2, 2); b.wire(v, 3, v2, 3); b.wire(v2, 3, p2, 1); b.wire(w1, 3, w1, 1)
    for x, y in [(5, -4), (5, -1), (-8, -4), (-8, -1), (8, -4), (8, -1), (-11, -4), (-11, -1)][:panels]: E(b, "solar-panel", x, y, w=3, h=3)
    if beat:
        next(e for e in b.ents if e["entity_number"] == p3)["control_behavior"]["circuit_condition"] = dict(first_signal=sig("signal-V"), comparator="=", constant=1)
        bt = B.dec(7, 7, [cond("signal-V", "<", beat, G)], [out("signal-V")]); k1 = E(b, "constant-combinator", 6, 8, control_behavior=constant([("signal-V", 1)])); b.wire(k1, 2, bt, 2); b.wire(bt, 4, bt, 2); b.wire(bt, 3, p3, 1)
    b.tap = (-2.5, 8)      # the combinator the hub's contents are wired to, on red
    return b
def tap(g, sf, b, wants, imports="nauvis"):
    """the hub's window and the wire tool: contents onto red at the plant's third combinator (b.tap); what it asks for"""
    x, y = b.tap
    g.lua(f"""local s=game.surfaces['{sf}'] local h=s.find_entities_filtered{{name='space-platform-hub'}}[1] local k=h.get_or_create_control_behavior() k.read_contents=true k.read_speed=true k.speed_signal={{type='virtual',name='signal-S'}}
local c=s.find_entity('decider-combinator',{{{x},{y}}}) or s.find_entities_filtered{{name='entity-ghost',position={{{x},{y}}}}}[1] c.get_wire_connector(defines.wire_connector_id.combinator_input_red,true).connect_to(h.get_wire_connector(defines.wire_connector_id.circuit_red,true))""")
    ask(g, sf, wants, imports)
def ask(g, sf, wants, imports="nauvis"):
    t = " ".join(f"q.set_slot({i+1},{{value={{type='item',name='{n}',quality='normal'}},min={c},import_from='{imports}',minimum_delivery_count={m}}})" for i, (n, (c, m)) in enumerate(wants.items()))
    g.lua(f"""local s=game.surfaces['{sf}'] local h=s.find_entities_filtered{{name='space-platform-hub'}}[1] local p=h.get_logistic_point(defines.logistic_member_index.space_platform_hub_requester) or h.get_logistic_point()[1]
local q for _,c in pairs(p.sections) do if c.is_manual then q=c end end q=q or p.add_section() for i=1,q.filters_count do q.clear_slot(i) end {t}""")
def route(g, name, stops):
    """the timetable: [(planet, [wait conditions as the game writes them])]"""
    r = ",".join("{station='"+n+"',wait_conditions={"+",".join(w)+"}}" for n, w in stops)
    g.lua(f"for _,p in pairs(F.platforms) do if p.name=='{name}' then p.schedule={{current=1,records={{{r}}}}} p.paused=false end end")
SECS = lambda n, k="and": f"{{type='time',compare_type='{k}',ticks={n*60}}}"
def again(g, sf, b):
    """now and then a floor tile between two pieces stays a ghost for ever though the hub holds the floor: order those ghosts away and paste the drawing once more"""
    g.lua(f"for _,q in pairs(game.surfaces['{sf}'].find_entities_filtered{{type={{'tile-ghost','entity-ghost'}}}}) do q.destroy() end"); g.run(1); return paste_on(g, sf, b)
def lay(g, sf, *boxes):
    """the floor brush: foundation ghosts over boxes (x0, y0, x1, y1), inclusive, before any machine is ordered"""
    t = ",".join(f"{{{x},{y}}}" for x0, y0, x1, y1 in boxes for x in range(x0, x1+1) for y in range(y0, y1+1))
    return g.lua(f"local s=game.surfaces['{sf}'] local n=0 for _,p in pairs{{{t}}} do if s.get_tile(p[1],p[2]).name=='empty-space' and #s.find_entities_filtered{{type='tile-ghost',area={{{{p[1]+.1,p[2]+.1}},{{p[1]+.9,p[2]+.9}}}}}}==0 then s.create_entity{{name='tile-ghost',inner_name='space-platform-foundation',position={{p[1]+.5,p[2]+.5}},force=F}} n=n+1 end end rcon.print(n)")
FLOOR = ((-8, -4, 7, 1), (-5, -7, 4, -5), (-11, 5, 7, 6), (-9, 7, 7, 11), (-3, 11, 1, 15), (4, 2, 4, 4), (-5, 2, -5, 4))
def noghosts(g, sf, limit=600): return g.until(f"game.surfaces['{sf}'].count_entities_filtered{{type={{'tile-ghost','entity-ghost'}}}}==0", limit, 10, "ship built")
def flush(g, sf):
    """the flush button on the short pipe behind the plant's right port and its pumps: while the ship is built the pump stands before the combinators that set its filter, and fuel gets in"""
    g.lua(f"for _,e in pairs(game.surfaces['{sf}'].find_entities_filtered{{name={{'pipe','pump'}},area={{{{1.1,8.1}},{{4.9,10.9}}}}}}) do e.clear_fluid_inside() end")
