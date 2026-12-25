"""Second game, step 40 (77h, 89h ...), to be run again whenever drills run dry: every electric drill on empty ground goes to the next free spot of its field, beside the prolonged belt. The number of drills stays."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
def iron_line(b): belt(b, [(-14, 87), (-14, 80)]); poles(b, [(-12, 76), (-10, 84), (-18, 84)], links=[((-12, 76), (-10, 84)), ((-10, 84), (-18, 84))])
def iron_east(b): belt(b, [(-8, 83), (-8, 65), (-13, 65)]); poles(b, [(-12, 71), (-4, 70), (-4, 77)], links=[((-12, 71), (-4, 70)), ((-4, 70), (-4, 77))])      # 98h: a branch through the untouched east
def copper_line(b): belt(b, [(-51, 37), (-35, 37), (-35, 31)]); poles(b, [(-37, 31), (-41, 36), (-48, 36)], links=[((-37, 31), (-41, 36)), ((-41, 36), (-48, 36))])      # 120h: the band in the south
def coal_line(b): belt(b, [(48, 62), (48, 51)]); poles(b, [(50, 50), (52, 54), (44, 54), (46, 60)], links=[((50, 50), (52, 54)), ((52, 54), (44, 54)), ((44, 54), (46, 60))])      # 116h: three of four coal drills had run dry, and with them all power
FIELDS = {"coal": ("{{36,44},{62,66}}", "50,46", coal_line, [(49, 51, 12), (49, 54, 12), (49, 57, 12), (45, 55, 4), (49, 60, 12), (45, 51, 4)]),
          "iron": ("{{-50,60},{0,95}}", "-9,76", iron_east, [(x, y, d) for y in (66, 69, 72, 75, 78, 81) for x, d in ((-11, 4), (-7, 12))]+[(-13, 82, 12), (-13, 85, 12), (-17, 72, 4), (-17, 75, 4)]),
          "copper": ("{{-64,16},{-30,45}}", "-45,37", copper_line, [(-47, 34, 8), (-44, 34, 8), (-40, 34, 8), (-47, 38, 0), (-43, 38, 0), (-40, 38, 0), (-51, 34, 8)])}
MIN = 2500
WEST = ("{{-170,60},{-120,100}}", "-146,84", [(-148, 77, 8), (-148, 81, 0), (-145, 77, 8), (-145, 81, 0), (-151, 77, 8), (-151, 81, 0)])      # step 48: where the home field's dry drills go
def ore(g, x, y): return int(g.lua(f"local o=0 if S.can_place_entity{{name='electric-mining-drill',position={{{x+1.5},{y+1.5}}},force=F,build_check_type=defines.build_check_type.blueprint_ghost}} and not S.find_entity('electric-mining-drill',{{{x+1.5},{y+1.5}}}) then for _,e in pairs(S.find_entities_filtered{{type='resource',area={{{{{x-.9},{y-.9}}},{{{x+3.9},{y+3.9}}}}}}}) do o=o+e.amount end end rcon.print(o)"))
def move(g, field, extra=0):
    """extra: drills out of stock on top of the dry ones"""
    area, place, line, spots = FIELDS[field]; dry = f"for _,e in pairs(S.find_entities_filtered{{name='electric-mining-drill',area={area}}}) do if e.status==defines.entity_status.no_minable_resources"
    n = int(g.lua(f"local n=0 {dry} then n=n+1 end end rcon.print(n)"))+extra
    if not n: return
    if extra == 0 and g.lua("rcon.print(S.find_entity('roboport',{8,8}).status==defines.entity_status.no_power and 1 or 0)") == "1": print("  !! no power"); return
    # the richest free spots, each at least a drill's length from the last chosen: two neighbours eat the same ground
    west = field == "iron" and g.lua("rcon.print(tostring(S.find_entity('transport-belt',{-147.5,80.5})~=nil))") == "true"
    if west: spots = WEST[2]
    best = [s for s in sorted(((ore(g, x, y), x, y, d) for x, y, d in spots), reverse=True) if s[0] >= MIN][:n]
    if not best: print("  !!", field, n, "drills dry and no spot left", flush=True); return
    g.lua(f"{dry} then e.order_deconstruction(F) end end"); have = Hand(g).stock("electric-mining-drill")[0]
    fetch(g, {"transport-belt": 26, "medium-electric-pole": 3, **({"electric-mining-drill": min(n, have)} if have else {})}); spid(g, "go", place); g.until(f"S.count_entities_filtered{{name='electric-mining-drill',to_be_deconstructed=true,area={area}}}==0", 300, 5, "up"); g.run(5); b = BP()
    if west: area = WEST[0]; spid(g, "go", WEST[1])
    else: line(b); g.paste(b)
    for o, x, y, d in best: b = BP(); E(b, "electric-mining-drill", x, y, d, w=3, h=3); print(field, "drill at", x, y, "ore", o, g.paste(b), flush=True)
    print("set", g.until(f"S.count_entities_filtered{{name='entity-ghost',area={area}}}==0", 600, 5, "drills"), g.clock(), flush=True); spid(g, "go", "14,4")
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.lua("for _,e in pairs(S.find_entities_filtered{name='burner-mining-drill'}) do if e.status==defines.entity_status.no_minable_resources then e.order_deconstruction(F) end end")
    if len(sys.argv) > 3: move(g, sys.argv[2], int(sys.argv[3]))
    else:
        for f in FIELDS: move(g, f)
