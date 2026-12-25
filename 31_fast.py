"""Second game, after step 9 (it takes the place of 11 to 14): assembler 2 learns modules, rails, purple packs, the electric furnace, a pack nearly gone first; speed modules for assembler 2, lab and plant;
the stone line when the kit's stone is gone (electric drills 3 -> 4: a real stall, bricks stand still); the electric furnace with its own block."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s14 = importlib.import_module("14_efurnace"); s11 = s14.s11; s9 = s14.s9; s7 = s9.s7; from brain import *
count = lambda g, n: int(g.lua(f"rcon.print(S.count_entities_filtered{{name='{n}'}})"))
def known(g, t): return g.lua(f"rcon.print(tostring(F.technologies['{t}'].researched))") == "true"
if __name__ == "__main__":
    g = Game(sys.argv[1]); h = Hand(g); learn(g); b = s9.whole(); n = s7.count(b); print(n)
    need = {k: n[k]-count(g, k) for k in ("decider-combinator", "arithmetic-combinator", "constant-combinator")}; print("need", need)
    # the control blocks of what stands, first; the electric furnace's comes when it can be made
    west = b.part(lambda x, y, name: x < 12.9); short = s7.count(west)["decider-combinator"]-count(g, "decider-combinator")
    relay(g, west, r5={"decider-combinator": need["decider-combinator"], "arithmetic-combinator": 4, "constant-combinator": 3, "iron-stick": 30, "engine-unit": 12}, r10={"speed-module": 2, "stone-brick": 0}, r20={"stone-brick": 60}, r25={"stone-brick": 60, "steel-plate": 80})
    print("list", short); built(g, 7200, "assembler 2, new list"); purge(g)
    for what, name, x, y, k, inv in (("assembler 2", "assembling-machine-2", -9.5, 10.5, 2, 4), ("lab", "lab", 2.5, 27.5, 2, 3), ("plant", "chemical-plant", .5, -.5, 3, 4)):
        targets(g, 10, speed_module=k); print("modules for", what, bring(g, {"speed-module": k}, 20000), g.clock(), flush=True); s11.modules(g, name, x, y, {"speed-module": list(range(k))}, inv); g.run(60)
    targets(g, 10, speed_module=0); g.save("s31a")
    targets(g, 5, electric_mining_drill=1, transport_belt=60); g.until("S.find_logistic_network_by_position({8,8},F).get_item_count('stone')<4", 14400, 60, "stone gone")
    print("drill", bring(g, {"electric-mining-drill": 1, "transport-belt": 40}, 14400), g.clock()); targets(g, 5, electric_mining_drill=0, transport_belt=30)
    fetch(g, {"electric-mining-drill": 1, "medium-electric-pole": 4, "transport-belt": 10}); spid(g, "go", "58,-7"); g.paste(s11.stone()); built(g, 1200, "stone line"); spid(g, "go", "14,4"); g.save("s31b")
