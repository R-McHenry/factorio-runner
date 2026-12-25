"""FAILED, not part of the rebuild. 400 belts to the copper 215 tiles north. It worked, but the walk there made the game generate ground with six nests; within half an hour (evolution 0.73) they had killed the power station, roboport and spidertron. The run went back to its save of 150h58. Never let ground beyond the start area be generated without guns.
No limit raised."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from brain import *
def line():
    b = BP(); belt(b, [(25, -206), (25, -228), (-70, -228), (-70, 37), (-52, 37)])
    p = [(-54, 38), (-62, 38), (-69, 38)]+[(-69, y) for y in range(30, -227, -8)]+[(-69, -227)]+[(x, -227) for x in range(-61, 20, 8)]+[(24, -227), (24, -219), (24, -213), (26, -213)]
    poles(b, p, links=list(zip(p, p[1:]))); return b
def drills():
    b = BP()
    for x, y, d in ((22, -216, 4), (26, -216, 12), (22, -212, 4), (26, -212, 12)): E(b, "electric-mining-drill", x, y, d, w=3, h=3)
    return b
def near(g, limit=240):
    q = "(function() local e=S.find_entities_filtered{name='spidertron'}[1] return (not e.autopilot_destination) and S.count_entities_filtered{type='entity-ghost',position=e.position,radius=19}==0 end)()"; return g.until(q, limit, 3, "ghosts near the spider")
def stop(g, x, y, limit=240): spid(g, "go", f"{x:g},{y:g}"); return near(g, limit)
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); b = line(); n = {}
    for e in b.ents: n[e["name"]] = n.get(e["name"], 0)+1
    print(n); targets(g, 5, transport_belt=n["transport-belt"]+20, medium_electric_pole=n["medium-electric-pole"]+6); print(bring(g, {"transport-belt": n["transport-belt"], "medium-electric-pole": n["medium-electric-pole"]}, 14400), g.clock(), flush=True)
    dry = "for _,e in pairs(S.find_entities_filtered{name='electric-mining-drill',area={{-64,16},{-30,45}}}) do "
    have = Hand(g).stock("electric-mining-drill")[0]; fetch(g, {"transport-belt": n["transport-belt"]+5, "medium-electric-pole": n["medium-electric-pole"]+3, **({"electric-mining-drill": min(4, have)} if have else {})}); targets(g, 5, transport_belt=30, medium_electric_pole=10)
    spid(g, "go", "-45,34"); g.run(12); g.lua(dry+"if e.status==defines.entity_status.no_minable_resources then e.order_deconstruction(F) end end"); print("dry drills up", g.until("(function() "+dry+"if e.to_be_deconstructed() then return false end end return true end)()", 200, 5, "up"), flush=True)
    g.paste(b); g.paste(drills())
    for p in [(-60, 36)]+[(-66, y) for y in range(22, -226, -26)]+[(-66, -224)]+[(x, -224) for x in range(-40, 20, 26)]+[(20, -222), (30, -212)]: print(p, stop(g, *p), g.clock(), flush=True)
    print(g.lua("rcon.print(S.count_entities_filtered{name='entity-ghost'}) for _,e in pairs(S.find_entities_filtered{name='electric-mining-drill',area={{10,-230},{40,-190}}}) do rcon.print(e.position.x..','..e.position.y..' '..e.status..' '..(e.mining_target and e.mining_target.amount or 0)) end"))
    spid(g, "requests", "clear", "construction-robot=10:10"); spid(g, "go", "-66,-224", "-66,30", "-20,45", "14,4"); g.save("s57")
