"""Step 23 (90h): copper drill and three iron drills on empty ground. The same eight electric drills set down again: two on copper's middle, two on the iron field's south; the lines' hands get faster (one plain hand let 0.8 ore a second in)."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
def copper():
    b = BP(); E(b, "electric-mining-drill", -46, 33, 4, w=3, h=3); E(b, "electric-mining-drill", -42, 33, 12, w=3, h=3); belt(b, [(-43, 35), (-43, 31)]); belt(b, [(-43, 30), (-42, 30)]); return b
def iron():
    b = BP(); E(b, "electric-mining-drill", -17, 83, 4, w=3, h=3); E(b, "electric-mining-drill", -13, 83, 12, w=3, h=3); belt(b, [(-14, 85), (-14, 80)]); poles(b, [(-12, 76), (-13, 82)], links=[((-12, 76), (-13, 82))]); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); drills = lambda: g.lua("rcon.print(S.count_entities_filtered{name='electric-mining-drill'}..' drills, ghosts '..S.count_entities_filtered{name='entity-ghost',ghost_name='electric-mining-drill'})")
    fetch(g, {"transport-belt": 12, "medium-electric-pole": 2}); spid(g, "go", "-7,75"); g.run(60)
    g.lua("for _,e in pairs(S.find_entities_filtered{name='electric-mining-drill'}) do if e.status==defines.entity_status.no_minable_resources then e.order_deconstruction(F) end end")
    g.until("S.count_entities_filtered{name='electric-mining-drill',to_be_deconstructed=true}==0", 600, 5, "empty drills up"); g.paste(copper()); g.paste(iron()); g.run(200); print(drills(), g.clock(), flush=True)
    spid(g, "go", "14,4"); g.run(100); print(drills(), upgrade(g, -14, 32, "inserter", "fast-inserter"), upgrade(g, -17, 30, "inserter", "fast-inserter"), flush=True)
    if "ghosts 0" not in drills():
        n = int(drills().split()[-1]); targets(g, 5, electric_mining_drill=n); print(bring(g, {"electric-mining-drill": n}, 5400), g.clock()); targets(g, 5, electric_mining_drill=0); fetch(g, {"electric-mining-drill": n}); spid(g, "go", "-7,75"); g.run(120); spid(g, "go", "14,4")
    print(drills(), Hand(g).status()[:300], g.clock()); g.save("s23")
