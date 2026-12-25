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
    if "floor" in sys.argv: M.fit(g, "space-platform-foundation", 60); M.hand(g, M.A_, None, M.AC); print(g.clock(), S9.net(g, "space-platform-foundation", "processing-unit", "rocket-fuel"))
    if "starter" in sys.argv: M.fit(g, "processing-unit", 20); M.fit(g, "space-platform-starter-pack", 1); M.hand(g, M.A_, None, M.AC); print(g.clock(), S9.net(g, "space-platform-starter-pack"))
    if "speed" in sys.argv:      # plastic was the ceiling (276h): three speed modules for the plant, two for assembler 2
        M.fit(g, "speed-module", 5); M.hand(g, M.A_, None, M.AC); print(D.aboard(g, speed_module=5)); L.walk(g, -8, -36)
        for m, n, inv in (("chemical-plant", 3, "chemical_plant_modules or defines.inventory.crafter_modules"), ("assembling-machine-2", 2, "assembling_machine_modules or defines.inventory.crafter_modules")):
            g.lua(f"local e={V}.find_entities_filtered{{name='{m}',force=F}}[1] local inv=defines.inventory.{inv} local t={{}} for i=0,{n-1} do t[#t+1]={{inventory=inv,stack=i,count=1}} end {V}.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='speed-module'}},items={{in_inventory=t}}}}}}}}")
        print(g.until(f"#{V}.find_entities_filtered{{type='item-request-proxy'}}==0", 120, 5, "modules"), g.lua(f"for _,m in pairs{{'chemical-plant','assembling-machine-2'}} do local e={V}.find_entities_filtered{{name=m,force=F}}[1] rcon.print(m..serpent.line(e.get_module_inventory().get_contents())..e.crafting_speed) end")); L.walk(g, *S9.HOME); P7.ask(g, trash="yes")
    if "beacon" in sys.argv:      # 281h: the plant is still the ceiling; one beacon with two speed modules south of it
        M.fit(g, "speed-module", 2); M.fit(g, "beacon", 1); M.hand(g, M.A_, None, M.AC); print(D.aboard(g, speed_module=2, beacon=1)); b = BP(); E(b, "beacon", -29, -8, w=3, h=3); b = at(b); L.walk(g, -14, -38); print(L.clear(g, b), paste_on(g, "vulcanus", b), L.ghosts(g, 60))
        g.lua(f"local e={V}.find_entities_filtered{{name='beacon',force=F}}[1] {V}.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='speed-module'}},items={{in_inventory={{{{inventory=defines.inventory.beacon_modules,stack=0,count=1}},{{inventory=defines.inventory.beacon_modules,stack=1,count=1}}}}}}}}}}}}")
        print(g.until(f"#{V}.find_entities_filtered{{type='item-request-proxy'}}==0", 120, 5, "modules"), g.lua(f"local e={V}.find_entities_filtered{{name='chemical-plant',force=F}}[1] rcon.print(e.crafting_speed)")); L.walk(g, *S9.HOME); P7.ask(g, trash="yes")
