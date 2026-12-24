"""Stage 8: the nests on the way are cleared by turrets the spider sets up; then it lays the line to the far copper."""
from s7_parts import *
import town2, sys
def turrets(spots, rounds=10):
    S = Sheet2()
    for x, y in spots: S.put("gun-turret", x, y, 0, items=[{"id": {"name": "piercing-rounds-magazine"}, "items": {"in_inventory": [{"inventory": 1, "stack": 0, "count": rounds}]}}])
    return S
def cluster(x, y, n, w=5): return [(x + 2 * (i % w) - w + 1, y + 2 * (i // w)) for i in range(n)]
def foes(r, x, y, rad=45): return r.js(f"local o={{_=0}} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{position={{{x},{y}}},radius={rad},force='enemy',type={{'unit-spawner','turret'}}}}) do o[e.type]=(o[e.type] or 0)+1 o._=o._+1 end return o")
def orders(r, x, y, rad=20): return int(r.lua(f"local a={{position={{{x},{y}}},radius={rad}}} a.type={{'entity-ghost','item-request-proxy'}} rcon.print(game.surfaces.nauvis.count_entities_filtered(a))"))
def creep(r, sp, target, steps, n=16):
    """Turret stands one after another towards a nest, the spider behind each. It goes on only while the stand before still kills;
    True when nothing is left. The spider never walks past a nest that lives."""
    r.say("nest at", target, foes(r, *target))
    for (x, y), (sx, sy) in steps:
        if foes(r, *target)["_"] == 0: break
        sp.walk((sx, sy)); r.lay(turrets(cluster(x, y, n, 8)), f"stand at {x},{y}", check=False)
        r.wait(lambda: orders(r, x, y) == 0, "", every=2 * SEC, limit=90 * SEC)
        left, t0 = foes(r, *target)["_"], r.tick
        while left and r.tick - t0 < 60 * SEC:
            r.go(5 * SEC); now = foes(r, *target)["_"]
            if now < left: left, t0 = now, r.tick
        r.say("  left", foes(r, *target), "spider health", r.lua("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] rcon.print(v and v.health or 'GONE')"))
    return foes(r, *target)["_"] == 0
def pick_up(r, sp, steps):
    for (x, y), at in steps: r.decon(x - 8, y - 6, x + 8, y + 10, ["gun-turret"]); sp.walk(at); r.go(25 * SEC)
A = [((486, -6), (486, 3)), ((486, -17), (486, -7)), ((486, -26), (486, -17)), ((486, -33), (486, -24)), ((486, -40), (486, -31))]
C = [((500, -160), (498, -151)), ((500, -171), (500, -161)), ((500, -179), (500, -170)), ((500, -186), (500, -177))]
def main(r):
    Q = Quads(r, QUAD); w = Workshop(r, benches(r), {**WANT, "gun-turret": 120, "piercing-rounds-magazine": 1200, "assembling-machine-2": 13}); w.benches.remove(6); sp = Spider(r)
    r.agenda = list(AGENDA3)
    w.until(lambda: r.stock("gun-turret") >= 120 and r.stock("piercing-rounds-magazine") >= 1200 and r.known("physical-projectile-damage-2") and r.known("weapon-shooting-speed-2") and r.stock("assembling-machine-2") >= 13, "guns and rounds", limit=90 * MIN)
    r.say(r.lua("local n=0 for _,m in pairs(game.surfaces.nauvis.find_entities_filtered{name='assembling-machine-1',force='player'}) do if m.order_upgrade{target='assembling-machine-2',force='player'} then n=n+1 end end rcon.print(n..' benches to be upgraded')"))
    sp.load({"gun-turret": 120, "piercing-rounds-magazine": 1200}); sp.walk((120, 23), (320, 24), (366, 47), (464, 47), (480, 12))
    if not creep(r, sp, (488, -42), A): raise SystemExit('the first nest stands')
    sp.walk((476, -20), (484, -100), (500, -146)); r.lay(turrets(cluster(505, -156, 12, 6)), "guard towards the northern nest"); r.go(60 * SEC)
    r.say("rounds left", sp.trunk()); r.save("s8a")
    return w, sp
def lay_line(r, w, sp):
    S, M = town2.whole2(); r.decon(476, -45, 496, 4, ['gun-turret']); sp.walk((486, 2), (486, -12), (486, -24)); r.go(40 * SEC); sp.walk((530, -140), (556, -145), (477, -100), (465, -100), (477, -60), (477, 20), (440, 50), (300, 45), (280, 5), (14, 4)); r.lay(S, "town 2"); r.splice((200, 57, 4))
    w.want.update({"gun-turret": 40, "piercing-rounds-magazine": 400})
    w.until(lambda: not {k for k in w.needs() if k in w.g and k in w.on}, "parts for the far line", limit=120 * MIN); r.save("s8b")
FAR2 = (240, -260, 600, 90)
ROUTE = [(x, y) for x in range(252, 312, 16) for y in (6, 23)] + [(x, 48) for x in range(312, 196, -16)] + [(208, 58)] + [(x, 35) for x in range(318, 350, 14)] + [(x, 48) for x in range(362, 470, 16)] + [(475, y) for y in range(34, -118, -16)] + [(494, y) for y in range(-40, -150, -14)] + [(510, -147)] + [(x, -144) for x in range(524, 566, 14)] + [(500, -34), (500, -12), (404, 60), (306, 50), (262, 66), (214, 62), (290, 0), (252, -60), (312, -56)]
def main2(r, w, sp):
    b = bill_of_ghosts(r, 190, -260, 600, 90); r.say("far bill", b); sp.load(b); sp.build(ROUTE); r.say("left", r.ghosts()); r.save("s8c")
AGENDA3 = "military military-2 physical-projectile-damage-1 weapon-shooting-speed-1 physical-projectile-damage-2 weapon-shooting-speed-2 oil-processing plastics sulfur-processing advanced-circuit chemical-science-pack battery flammables modules speed-module productivity-module bulk-inserter inserter-capacity-bonus-1 explosives military-science-pack military-3".split()
if __name__ == "__main__":
    if sys.argv[1:] == ["nest"]: r = Run(); r.load("s7a"); main(r); sys.exit()          # first this, then the line
    r = Run(); r.load("s8a"); Q = Quads(r, QUAD); w = Workshop(r, benches(r), {**WANT, "gun-turret": 40, "piercing-rounds-magazine": 400}); w.benches.remove(6); sp = Spider(r); lay_line(r, w, sp); main2(r, w, sp)
