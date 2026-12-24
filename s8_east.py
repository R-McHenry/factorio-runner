"""Stage 8: the nests on the way are cleared by turrets the spider sets up; then it lays the line to the far copper."""
from s7_parts import *
import town2
def turrets(spots, rounds=10):
    S = Sheet2()
    for x, y in spots: S.put("gun-turret", x, y, 0, items=[{"id": {"name": "firearm-magazine"}, "items": {"in_inventory": [{"inventory": 1, "stack": 0, "count": rounds}]}}])
    return S
def cluster(x, y, n, w=5): return [(x + 2 * (i % w) - w + 1, y + 2 * (i // w)) for i in range(n)]
def foes(r, x, y, rad=45): return r.js(f"local o={{_=0}} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{position={{{x},{y}}},radius={rad},force='enemy',type={{'unit-spawner','turret'}}}}) do o[e.type]=(o[e.type] or 0)+1 o._=o._+1 end return o")
def orders(r, x, y, rad=20): return int(r.lua(f"local a={{position={{{x},{y}}},radius={rad}}} a.type={{'entity-ghost','item-request-proxy'}} rcon.print(game.surfaces.nauvis.count_entities_filtered(a))"))
def creep(r, sp, target, steps, n=12, hold=90 * SEC):
    """Turret stands one after another towards a nest; the spider waits behind each. Then everything comes back into the trunk."""
    r.say("nest at", target, foes(r, *target))
    for (x, y), (sx, sy) in steps:
        sp.walk((sx, sy)); r.lay(turrets(cluster(x, y, n)), f"stand at {x},{y}", check=False)
        r.wait(lambda: orders(r, x, y) == 0, "", every=2 * SEC, limit=2 * MIN); r.go(hold); r.say("  left", foes(r, *target))
    return foes(r, *target)["_"] == 0
def pick_up(r, sp, steps):
    for (x, y), at in steps: r.decon(x - 8, y - 6, x + 8, y + 10, ["gun-turret"]); sp.walk(at); r.go(25 * SEC)
A = [((486, -6), (486, 3)), ((486, -17), (486, -7)), ((486, -28), (486, -18))]
C = [((500, -160), (498, -151)), ((500, -171), (500, -161)), ((500, -181), (500, -171))]
def main(r):
    Q = Quads(r, QUAD); w = Workshop(r, benches(r), {**WANT, "gun-turret": 72, "firearm-magazine": 1000, "assembling-machine-2": 13}); w.benches.remove(6); sp = Spider(r)
    r.agenda = list(AGENDA3)
    w.until(lambda: r.stock("gun-turret") >= 72 and r.stock("firearm-magazine") >= 1000 and r.stock("assembling-machine-2") >= 13, "guns and rounds", limit=90 * MIN)
    r.say(r.lua("local n=0 for _,m in pairs(game.surfaces.nauvis.find_entities_filtered{name='assembling-machine-1',force='player'}) do if m.order_upgrade{target='assembling-machine-2',force='player'} then n=n+1 end end rcon.print(n..' benches to be upgraded')"))
    sp.load({"gun-turret": 72, "firearm-magazine": 1000}); sp.walk((120, 23), (320, 24), (366, 47), (464, 47), (480, 12))
    creep(r, sp, (488, -42), A); sp.walk((476, -20), (476, -80), (484, -120), (498, -148)); creep(r, sp, (500, -193), C)
    r.say("rounds left", sp.trunk()); r.save("s8a")
    return w, sp
def lay_line(r, w, sp):
    S, M = town2.whole2(); sp.walk((530, -140), (556, -145), (477, -130), (470, -170), (477, -60), (477, 20), (440, 50), (300, 45), (280, 5), (14, 4)); r.lay(S, "town 2"); r.splice((200, 57, 4))
    w.until(lambda: not {k for k in w.needs() if k in w.g and k in w.on}, "parts for the far line", limit=120 * MIN); r.save("s8b")
FAR2 = (240, -260, 600, 90)
ROUTE = [(x, y) for x in range(252, 312, 16) for y in (6, 23)] + [(x, 48) for x in range(312, 196, -16)] + [(208, 58)] + [(x, 35) for x in range(318, 350, 14)] + [(x, 48) for x in range(362, 470, 16)] + [(475, y) for y in range(34, -180, -16)] + [(476, -188), (490, -130), (492, -146), (508, -147)] + [(x, -144) for x in range(524, 562, 14)]
def main2(r, w, sp):
    b = bill_of_ghosts(r, 190, -260, 600, 90); r.say("far bill", b); sp.load(b); sp.build(ROUTE); r.say("left", r.ghosts()); r.save("s8c")
AGENDA3 = "oil-processing plastics sulfur-processing advanced-circuit chemical-science-pack battery flammables modules speed-module productivity-module bulk-inserter inserter-capacity-bonus-1 explosives military-science-pack physical-projectile-damage-1 weapon-shooting-speed-1 physical-projectile-damage-2 weapon-shooting-speed-2".split()
if __name__ == "__main__":
    r = Run(); r.load("s7a"); w, sp = main(r)
