"""Second game, step 40 (77h, 89h ...), to be run again whenever drills run dry: every electric drill on empty ground goes to the next free spot of its field, beside the prolonged belt. The number of drills stays."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
def iron_line(b): belt(b, [(-14, 87), (-14, 80)]); poles(b, [(-12, 76), (-10, 84), (-18, 84)], links=[((-12, 76), (-10, 84)), ((-10, 84), (-18, 84))])
def copper_line(b): belt(b, [(-54, 30), (-46, 30)]); poles(b, [(-44, 31), (-46, 31), (-53, 31)], links=[((-44, 31), (-46, 31)), ((-46, 31), (-53, 31))])
FIELDS = {"iron": ("{{-50,60},{0,95}}", "-9,76", iron_line, [(-17, 82, 4), (-13, 82, 12), (-17, 85, 4), (-13, 85, 12), (-17, 72, 4), (-17, 75, 4), (-13, 72, 12)]),
          "copper": ("{{-64,16},{-30,45}}", "-45,37", copper_line, [(-49, 27, 8), (-52, 27, 8), (-52, 31, 0), (-49, 31, 0), (-55, 27, 8), (-55, 31, 0)])}
def move(g, field):
    area, place, line, spots = FIELDS[field]; dry = f"for _,e in pairs(S.find_entities_filtered{{name='electric-mining-drill',area={area}}}) do if e.status==defines.entity_status.no_minable_resources"
    n = int(g.lua(f"local n=0 {dry} then n=n+1 e.order_deconstruction(F) end end rcon.print(n)"))
    if not n: return
    have = Hand(g).stock("electric-mining-drill")[0]; fetch(g, {"transport-belt": 12, "medium-electric-pole": 3, **({"electric-mining-drill": min(n, have)} if have else {})}); spid(g, "go", place); g.until(f"S.count_entities_filtered{{name='electric-mining-drill',to_be_deconstructed=true,area={area}}}==0", 300, 5, "up"); g.run(5); b = BP(); line(b); g.paste(b); left = n
    for x, y, d in spots:
        if left and g.lua(f"rcon.print(S.find_entity('electric-mining-drill',{{{x+1.5},{y+1.5}}}) and 1 or 0)") == "0": b = BP(); E(b, "electric-mining-drill", x, y, d, w=3, h=3); g.paste(b); left -= 1
    print(field, "dry", n, "no spot for", left, "set", g.until(f"S.count_entities_filtered{{name='entity-ghost',area={area}}}==0", 600, 5, "drills"), g.clock(), flush=True); spid(g, "go", "14,4")
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.lua("for _,e in pairs(S.find_entities_filtered{name='burner-mining-drill'}) do if e.status==defines.entity_status.no_minable_resources then e.order_deconstruction(F) end end")
    for f in FIELDS: move(g, f)
