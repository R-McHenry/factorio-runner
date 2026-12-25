"""Step 87 (283h): more kinds of science on Vulcanus. Assembler 2's list is swapped: production packs (rails, electric furnace, productivity module) in place of concrete, rocket fuel, density structure and electric engines; the foundry casts iron sticks too.
The list keeps its length and one recipe with a fluid, so every combinator stays on its place (a moved one keeps its old wires). 87_sciences.py GAME [production|utility]"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
D = importlib.import_module("82_doors"); O, M = D.O, D.M; from vulcan import *; V, SP, L, S9, P7, st = O.V, O.SP, O.L, O.S9, O.P7, O.st
LISTS = {"production": [("landfill", 60, 4), "production-science-pack", "chemical-science-pack", "logistic-science-pack", ("electric-furnace", 1, 1), ("productivity-module", 1, 2), ("processing-unit", 1, 4), "rail", "advanced-circuit", "engine-unit", "inserter", "transport-belt", "electronic-circuit"],
         "utility": [("landfill", 60, 4), "utility-science-pack", "chemical-science-pack", "logistic-science-pack", "flying-robot-frame", ("processing-unit", 1, 4), ("low-density-structure", 1, 3), ("electric-engine-unit", 1, 5, [st("lubricant", 200)]), "advanced-circuit", "engine-unit", "inserter", "transport-belt", "electronic-circuit"]}
# 299h: every pack Vulcanus can make in one list, no more swapping: six columns more to the west, the lava pipe goes under them
LISTS["all"] = [("landfill", 60, 4), "utility-science-pack", "production-science-pack", "chemical-science-pack", "logistic-science-pack", "automation-science-pack", "flying-robot-frame", ("electric-furnace", 1, 1), ("productivity-module", 1, 2), ("processing-unit", 1, 4), ("low-density-structure", 1, 3), ("electric-engine-unit", 1, 5, [st("lubricant", 200)]), "rail", "advanced-circuit", "engine-unit", "iron-stick", "inserter", "transport-belt", "electronic-circuit"]
ORDERS = {"all": {"landfill": 100000, "utility-science-pack": 60, "production-science-pack": 60, "chemical-science-pack": 60, "logistic-science-pack": 60, "automation-science-pack": 60, "flying-robot-frame": 5, "electric-furnace": 5, "productivity-module": 5, "processing-unit": 20, "low-density-structure": 20, "electric-engine-unit": 10, "rail": 150, "advanced-circuit": 60, "engine-unit": 30, "iron-stick": 100, "inserter": 20, "transport-belt": 20, "electronic-circuit": 200},
          "production": {"landfill": 100000, "production-science-pack": 100, "chemical-science-pack": 100, "logistic-science-pack": 100, "electric-furnace": 5, "productivity-module": 5, "processing-unit": 0, "rail": 200, "advanced-circuit": 60, "engine-unit": 40, "inserter": 20, "transport-belt": 20, "electronic-circuit": 200},
          "utility": {"landfill": 100000, "utility-science-pack": 150, "chemical-science-pack": 150, "logistic-science-pack": 150, "flying-robot-frame": 10, "processing-unit": 20, "low-density-structure": 30, "electric-engine-unit": 10, "advanced-circuit": 60, "engine-unit": 40, "inserter": 20, "transport-belt": 20, "electronic-circuit": 200}}
def swap(g, k):
    b = at(D.doors(am2=LISTS[k])); h = b.part(lambda x, y, n: "combinator" in n and x < -11.9 and (-31.2 < y < -26.1 or -21.1 < y < -16.4)); need = M.lack(g, h); need.pop("x"); print("needs", need)
    need.pop("decider-combinator", None)      # the two for iron sticks: never came; assembler 2 cuts sticks by hand order
    for n, c in {"production": {"iron-stick": 400}, "utility": {"automation-science-pack": 130}}[k].items(): M.fit(g, n, c)
    M.hand(g, M.A_, None, M.AC); print(D.aboard(g, **{n.replace("-", "_"): c for n, c in need.items()}) if need else ""); L.walk(g, -14, -32)
    f = {n: v for n, v in zip(("molten-iron", "molten-copper", "pipe", "iron-gear-wheel", "copper-cable", "copper-plate", "iron-plate", "steel-plate", "iron-stick"), (12000, 12000, 100, 100, 800, 200, 300, 600, 200))}
    print(paste_on(g, "vulcanus", h), L.ghosts(g, 60)); vset(g, 5, **{n.replace("-", "_"): v for n, v in ORDERS[k].items()}); vset(g, 15, **{n.replace("-", "_"): v for n, v in f.items()}); g.run(1); M.flush(g); L.walk(g, *S9.HOME); P7.ask(g, trash="yes")
    g.lua("F.research_queue={} F.add_research('%s')" % {"production": "elevated-rail", "utility": "worker-robots-speed-3"}[k])
    # the lab's chest asks for the new packs, the brick furnace beside it for more stone
    g.lua(f"local c={V}.find_entity('requester-chest',{{14.5,-18.5}}) local q for _,z in pairs(c.get_logistic_point(defines.logistic_member_index.logistic_container).sections) do if z.is_manual then q=z end end for i,n in pairs{{'automation-science-pack','logistic-science-pack','chemical-science-pack','production-science-pack','utility-science-pack'}} do q.set_slot(i,{{value={{type='item',name=n,quality='normal'}},min=10}}) end")
def widen(g):
    """the parts and the ground for the six new columns, then the whole row pasted over"""
    b = at(D.doors(am2=LISTS["all"])); h = b.part(lambda x, y, n: ("combinator" in n or n == "medium-electric-pole") and x < -11.9 and -31.2 < y < -26.1); need = M.lack(g, h); need.pop("x"); print("needs", need)
    M.fit(g, "electronic-circuit", 5*need.get("decider-combinator", 0)+10)
    for n, c in {**need, "pipe-to-ground": 2}.items(): M.fit(g, n, c)
    M.hand(g, M.A_, None, M.AC); print(D.aboard(g, pipe_to_ground=2, **{n.replace("-", "_"): c for n, c in need.items()})); L.walk(g, -24, -32)
    g.lua(f"for y=-32.5,-24.5 do local e={V}.find_entity('pipe',{{-29.5,y}}) if e then e.order_deconstruction(F) end end"); print(g.until(f"{V}.count_entities_filtered{{name='pipe',area={{{{-29.9,-32.9}},{{-29.1,-24.1}}}}}}==0", 200, 3, "pipe up"))
    p = BP(); M.ptg(p, -30, -33, 0); M.ptg(p, -30, -25, 8); print(paste_on(g, "vulcanus", p), paste_on(g, "vulcanus", h), L.ghosts(g, 90), "still short", M.lack(g, h))
    vset(g, 5, **{n.replace("-", "_"): v for n, v in ORDERS["all"].items()}); g.run(1); M.flush(g); L.walk(g, *S9.HOME); P7.ask(g, trash="yes")
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False
    if "all" in sys.argv: widen(g); sys.exit()
    for k in LISTS:
        if k in sys.argv: swap(g, k)
