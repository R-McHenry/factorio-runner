"""Step 65 (172h): the very last 2,200 copper ore at home, in three scraps: the six dry drills come up, three go down. (Less than two rockets' worth; copper then has to come from Vulcanus.)"""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from brain import *
def last():
    b = BP()
    for x, y, d in ((-50, 34, 8), (-47, 42, 0), (-57, 32, 4)): E(b, "electric-mining-drill", x, y, d, w=3, h=3)
    belt(b, [(-46, 41), (-44, 41), (-44, 37)]); belt(b, [(-54, 33), (-54, 30)])
    return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); A = "{{-64,16},{-30,48}}"
    g.lua(f"for _,e in pairs(S.find_entities_filtered{{name='electric-mining-drill',area={A}}}) do e.order_deconstruction(F) end local p=S.find_entity('medium-electric-pole',{{-47.5,36.5}}) if p then p.order_deconstruction(F) end for _,e in pairs(S.find_entities_filtered{{type='transport-belt',position={{-43.5,38.5}}}}) do e.order_deconstruction(F) end")
    print(fetch(g, {"electric-mining-drill": 3, "transport-belt": 16, "medium-electric-pole": 5}, 60)); spid(g, "go", "-46,34"); g.until(f"S.count_entities_filtered{{name='electric-mining-drill',area={A}}}==0", 200, 5, "old ones up"); g.run(5)
    b = last(); P = [(-47, 34), (-47, 38), (-49, 41), (-58, 31), (-48, 45)]
    for p in P[:3]: E(b, "medium-electric-pole", *p)
    print(g.paste(b)); g.run(60)
    print(g.clock(), g.lua(f"for _,e in pairs(S.find_entities_filtered{{name='entity-ghost'}}) do rcon.print(e.ghost_name..e.position.x..','..e.position.y) end for _,e in pairs(S.find_entities_filtered{{name='electric-mining-drill',area={A}}}) do rcon.print(e.position.x..','..e.position.y..' '..e.status) end"))
