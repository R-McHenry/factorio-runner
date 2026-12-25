"""Step 92 (308h): Vulcanus' assembler 3 (one of its tier there), red circuits only: with plastic enough they took most of assembler 2's time. Stops by circuit at 300 in its chest. 92_am3.py GAME"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
D = importlib.import_module("82_doors"); O, M = D.O, D.M; from vulcan import *; V, SP, L, S9, P7 = O.V, O.SP, O.L, O.S9, O.P7
def reds():
    """world cells"""
    b = BP(); E(b, "requester-chest", 20, -34, **req({"copper-cable": 200, "electronic-circuit": 100, "plastic-bar": 100})); E(b, "fast-inserter", 21, -34, 12); E(b, "assembling-machine-3", 22, -35, w=3, h=3, recipe="advanced-circuit")
    i = E(b, "fast-inserter", 25, -34, 12, control_behavior=dict(circuit_enabled=True, circuit_condition=dict(first_signal=dict(name="advanced-circuit"), comparator="<", constant=300))); c = E(b, "passive-provider-chest", 26, -34); b.wire(i, 1, c, 1); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False; b = reds(); need = M.lack(g, b); need.pop("x"); have = S9.net(g, *need, "assembling-machine-2"); short = {n for n, c in need.items() if have[n] < c}; print(need, short)
    if "assembling-machine-3" in short:
        M.fit(g, "advanced-circuit", 18); M.fit(g, "speed-module", 4)
        while S9.net(g, "assembling-machine-2")["assembling-machine-2"] < 2:
            k = S9.net(g, "assembling-machine-2")["assembling-machine-2"]; M.fit(g, "assembling-machine-1", 1); M.fit(g, "assembling-machine-2", k+1)
            if S9.net(g, "assembling-machine-2")["assembling-machine-2"] == k: sys.exit("no assembler 2")
        M.fit(g, "assembling-machine-3", 1)
    for n in ("requester-chest", "passive-provider-chest"):
        if n in short: M.fit(g, "advanced-circuit", 3); M.fit(g, "steel-chest", 1); M.fit(g, n, 1)
    M.hand(g, M.A_, None, M.AC); print(D.aboard(g, **{n.replace("-", "_"): c for n, c in need.items()})); L.walk(g, 18, -32); print(paste_on(g, "vulcanus", b), L.ghosts(g, 60), M.lack(g, b)); L.walk(g, *S9.HOME); P7.ask(g, trash="yes"); g.run(60)
    print(g.clock(), g.lua(f"local a={V}.find_entities_filtered{{name='assembling-machine-3',force=F}}[1] rcon.print(a and a.status..' made '..a.products_finished or 'none')"))
