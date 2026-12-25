"""Step 11: assembler 2 learns modules, rails, production packs, the beacon, assembler 3 and the silo; a stone line.
Limit raised: electric drills 3 -> 4, the fourth on stone (the kit's stone is gone, a real stall: bricks and rails stand still)."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s7 = importlib.import_module("07_second"); s9 = importlib.import_module("09_fluids"); s10 = importlib.import_module("10_iron2")
from brain import *
PU, RF, CON, EEU = [x for x in s9.AM2 if isinstance(x, tuple)]
AM2 = ["speed-module", "productivity-module", "beacon", "assembling-machine-3", "rocket-silo", "advanced-circuit", "engine-unit", "pump", "storage-tank", "electric-furnace", PU, RF, CON, EEU, "low-density-structure", ("rail", 12, None), "inserter", "fast-inserter",
       "production-science-pack", "chemical-science-pack", "logistic-science-pack", "automation-science-pack"]
T2 = {**s9.T2, "advanced-circuit": 40, "rail": 0, "production-science-pack": 0, "electric-furnace": 0, "productivity-module": 0}
s9.AM2, s9.T2 = AM2, T2; s7.T1.update({"engine-unit": 12, "iron-stick": 60})
def stone():
    b = BP(); E(b, "electric-mining-drill", 65, -13, 12, w=3, h=3); belt(b, [(64, -12), (33, -12)])
    E(b, "inserter", 32, -12, 4, **capped("stone", 1000)); E(b, "passive-provider-chest", 31, -12)
    c = [(13, -10), (20, -6), (29, -6), (31, -10), (40, -10), (49, -10), (58, -10), (63, -10)]; poles(b, c, links=list(zip(c, c[1:]))); return b
def modules(g, name, x, y, items, inv):
    """ask for modules in a machine, as its window lets a player do; robots bring them"""
    plan = ",".join(f"{{id={{name='{m}'}},items={{in_inventory={{{','.join(f'{{inventory={inv},stack={k}}}' for k in ks)}}}}}}}" for m, ks in items.items())
    g.lua(f"local e=S.find_entity('{name}',{{{x},{y}}}) S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{plan}}}}}")
if __name__ == "__main__":
    g = Game(sys.argv[1]); h = Hand(g); learn(g); b = s9.whole(); g.paste(b); tidy(g, b); s9.orders(g, b, speed_module=4); built(g, 3600, "assembler 2, new list")
    targets(g, 0, solid_fuel=40000); targets(g, 5, decider_combinator=2, constant_combinator=1, pipe_to_ground=0, pipe=20, transport_belt=60); targets(g, 10, pump=0, storage_tank=0, speed_module=4)
    targets(g, 20, stone_brick=40); print("stone", g.until("S.find_logistic_network_by_position({8,8},F).get_item_count('stone')<2", 3600, 20, "stone gone"), g.clock())
    print("speed modules", bring(g, {"speed-module": 2}, 14400), g.clock())
    modules(g, "assembling-machine-2", -9.5, 10.5, {"speed-module": [0, 1]}, 4)
    targets(g, 5, electric_mining_drill=1); print("drill", bring(g, {"electric-mining-drill": 1, "transport-belt": 40}, 7200), g.clock()); targets(g, 5, electric_mining_drill=0, transport_belt=30)
    print("modules for the lab", bring(g, {"speed-module": 2}, 14400), g.clock()); targets(g, 10, speed_module=0); modules(g, "lab", 2.5, 27.5, {"speed-module": [0, 1]}, 3)
    fetch(g, {"electric-mining-drill": 1, "medium-electric-pole": 2, "transport-belt": 5}); spid(g, "go", "58,-7"); g.paste(stone()); built(g, 1200, "stone line"); spid(g, "go", "14,4"); g.save("s11"); print(h.status()[:900])
