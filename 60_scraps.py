"""Step 60 (162h): the last 12,000 copper ore at home, in scraps of 1 to 3,000: six drills on them, each with a few belts to the old line."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from brain import *
def scraps():
    b = BP()
    for x, y, d in ((-57, 30, 4), (-58, 26, 8), (-53, 34, 8), (-45, 39, 0), (-36, 38, 0), (-45, 24, 8)): E(b, "electric-mining-drill", x, y, d, w=3, h=3)
    E(b, "transport-belt", -54, 31, 0); belt(b, [(-57, 29), (-54, 29)]); b.ents[-1]["direction"] = 8; E(b, "transport-belt", -52, 37, 4); E(b, "transport-belt", -44, 38, 0); belt(b, [(-44, 27), (-44, 29)])
    q = E(b, "medium-electric-pole", -41, 36); r = E(b, "medium-electric-pole", -37, 38); b.wire(q, 5, r, 5); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.until("(function() for _,e in pairs(S.find_entities_filtered{name='electric-mining-drill',area={{-64,16},{-30,45}}}) do if e.to_be_deconstructed() then return false end end return true end)()", 5, 5, "")
    print(fetch(g, {"electric-mining-drill": 6, "transport-belt": 20, "medium-electric-pole": 3}, 60)); spid(g, "go", "-46,32"); g.until("S.count_entities_filtered{name='electric-mining-drill',area={{-64,16},{-30,45}}}==0", 200, 5, "old ones up"); print(g.paste(scraps())); g.run(60)
    print(g.clock(), g.lua("for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do rcon.print(e.ghost_name..e.position.x..','..e.position.y) end for _,e in pairs(S.find_entities_filtered{name='electric-mining-drill',area={{-64,16},{-30,45}}}) do rcon.print(e.position.x..','..e.position.y..' '..e.status) end")); spid(g, "requests", "clear", "construction-robot=10:10"); spid(g, "go", "14,4")
