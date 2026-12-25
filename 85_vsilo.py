"""Step 85 (273h): the rocket silo of Vulcanus, made by assembler 2 on a hand order when all lies in stock, set south-east of the lab with its own request chest; then the starter pack and the science platform's parts. 85_vsilo.py GAME [silo] [starter] [parts]"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
D = importlib.import_module("82_doors"); O, M = D.O, D.M; from vulcan import *; V, SP, L, S9, P7 = O.V, O.SP, O.L, O.S9, O.P7
NEED = {"steel-plate": 1000, "concrete": 1000, "processing-unit": 200, "electric-engine-unit": 200, "pipe": 100}
def lacks(g, need): n = S9.net(g, *need); return {k: v-n[k] for k, v in need.items() if n[k] < v}
def silo():
    b = BP(); E(b, "rocket-silo", 16, -11, w=9, h=9, recipe="rocket-part", use_transitional_requests=True); E(b, "fast-inserter", 15, -7, 12); E(b, "requester-chest", 14, -7, **req({"processing-unit": 10, "low-density-structure": 10, "rocket-fuel": 10}))
    p = E(b, "medium-electric-pole", 15, -9); q = E(b, "medium-electric-pole", 17, -13); b.wire(p, 5, q, 5); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False
    if "silo" in sys.argv:
        print("short of", lacks(g, NEED))
        if lacks(g, NEED): sys.exit(1)
        if not S9.net(g, "requester-chest")["requester-chest"]: M.fit(g, "steel-chest", 1); M.fit(g, "electronic-circuit", 3); M.fit(g, "advanced-circuit", 1); M.fit(g, "requester-chest", 1)
        M.fit(g, "rocket-silo", 1); M.hand(g, M.A_, None, M.AC); print(D.aboard(g, rocket_silo=1, fast_inserter=1, requester_chest=1, medium_electric_pole=1), L.trunk(g)); L.walk(g, 10, -16); b = silo(); L.clear(g, b); print(paste_on(g, "vulcanus", b), L.ghosts(g, 100), g.clock()); L.walk(g, *S9.HOME); P7.ask(g, trash="yes")
