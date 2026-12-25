"""Step 89 (300h): Vulcanus' assembler 1 (one of its tier there). Assembler 2 spent half its time on green circuits; this one makes nothing else and stops by circuit at 600 in its chest. 89_am1.py GAME"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
D = importlib.import_module("82_doors"); O, M = D.O, D.M; from vulcan import *; V, SP, L, S9, P7 = O.V, O.SP, O.L, O.S9, O.P7
def circuits():
    """world cells"""
    b = BP(); E(b, "requester-chest", 10, -27, **req({"copper-cable": 200, "iron-plate": 80})); E(b, "fast-inserter", 11, -27, 12); E(b, "assembling-machine-1", 12, -28, w=3, h=3, recipe="electronic-circuit")
    i = E(b, "fast-inserter", 15, -27, 12, control_behavior=dict(circuit_enabled=True, circuit_condition=dict(first_signal=dict(name="electronic-circuit"), comparator="<", constant=600)))
    c = E(b, "passive-provider-chest", 16, -27); b.wire(i, 1, c, 1); u, w = E(b, "medium-electric-pole", 11, -26), E(b, "medium-electric-pole", 16, -25); b.wire(u, 5, w, 5); return b      # the second one: the out hand stood half a tile outside the first one's reach
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False; b = circuits(); need = M.lack(g, b); need.pop("x"); print(need); have = S9.net(g, *need); short = {n: c for n, c in need.items() if have[n] < c}
    if short:
        if len(short) > 1: M.fit(g, "electronic-circuit", 12); M.fit(g, "advanced-circuit", 2)
        if "assembling-machine-1" in short: M.fit(g, "assembling-machine-1", 1)
        for n in ("requester-chest", "passive-provider-chest"):
            if n in short: M.fit(g, "steel-chest", 1); M.fit(g, "electronic-circuit", 3); M.fit(g, "advanced-circuit", 1); M.fit(g, n, 1)
        for n, c in short.items(): M.fit(g, n, c)
        M.hand(g, M.A_, None, M.AC)
    print(D.aboard(g, **{n.replace("-", "_"): c for n, c in need.items()})); L.walk(g, 8, -24); print(paste_on(g, "vulcanus", b), L.ghosts(g, 60), M.lack(g, b))
    print(g.lua(f"local p={V}.find_entity('medium-electric-pole',{{11.5,-25.5}}) local q={V}.find_entity('medium-electric-pole',{{14.5,-20.5}}) local c=defines.wire_connector_id.pole_copper if p then p.get_wire_connector(c,true).connect_to(q.get_wire_connector(c,true)) end local a={V}.find_entities_filtered{{name='assembling-machine-1',force=F}}[1] rcon.print(a and a.get_recipe() and a.get_recipe().name or 'no recipe')")); L.walk(g, *S9.HOME); P7.ask(g, trash="yes"); g.run(30)
    print(g.clock(), g.lua(f"local a={V}.find_entities_filtered{{name='assembling-machine-1',force=F}}[1] rcon.print(a.status..' made '..a.products_finished)"))
