"""Second game, step 40 (77h), to be run again whenever drills run dry: every electric drill on empty ground on the iron field goes to the next free spot beside the main belt's prolonged south end. The number of drills stays."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
SPOTS = [(-17, 82, 4), (-13, 82, 12), (-17, 85, 4), (-13, 85, 12), (-17, 72, 4), (-17, 75, 4), (-13, 72, 12), (-29, 72, 4), (-29, 75, 4)]
def line():
    b = BP(); belt(b, [(-14, 87), (-14, 80)]); poles(b, [(-12, 76), (-10, 84), (-18, 84)], links=[((-12, 76), (-10, 84)), ((-10, 84), (-18, 84))]); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); area = "{{-50,60},{0,95}}"; dry = f"for _,e in pairs(S.find_entities_filtered{{name='electric-mining-drill',area={area}}}) do if e.status==defines.entity_status.no_minable_resources"
    n = int(g.lua(f"local n=0 {dry} then n=n+1 e.order_deconstruction(F) end end rcon.print(n)")); print("dry", n)
    if n:
        fetch(g, {"transport-belt": 12, "medium-electric-pole": 3}); spid(g, "go", "-9,76"); g.until(f"S.count_entities_filtered{{name='electric-mining-drill',to_be_deconstructed=true,area={area}}}==0", 300, 5, "up"); g.run(5); g.paste(line())
        for x, y, d in SPOTS:
            if n and g.lua(f"rcon.print(S.find_entity('electric-mining-drill',{{{x+1.5},{y+1.5}}}) and 1 or 0)") == "0": b = BP(); E(b, "electric-mining-drill", x, y, d, w=3, h=3); g.paste(b); n -= 1
        print("set", g.until(f"S.count_entities_filtered{{name='entity-ghost',area={area}}}==0", 600, 5, "drills")); spid(g, "go", "14,4")
