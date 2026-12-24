"""Stage 21: fire. At 49:55 a wave of ninety from the northwest walked through guns and lasers, cut the water and put the lights out for good.
Fifty packs teach the flamethrower turret, and since stage 18 crude runs through the house: a pipe of its own goes round the west and the south,
and the turrets stand in it like beads, each passing the crude to the next. Runs from s17h0 (46:55)."""
from s19_power import *
LEARN21 = ["flamethrower", "refined-flammables-1", "laser-shooting-speed-1", "refined-flammables-2", "laser-weapons-damage-2", "laser-shooting-speed-2", "stronger-explosives-3", "logistic-system", "braking-force-1"]
def begin21(name):
    r, sp, w, g = begin17(name); COAL.append(over); g.sheets["town 1"] = town1_now; g.sheets["depots"] = depot_yard; fleet(r, g, 7); quads(w); w.only = True
    r.agenda = list(LEARN21); r.lua("while #game.forces.player.research_queue>0 do game.forces.player.cancel_current_research() end rcon.print(1)"); r.study(); return r, sp, w, g
def tidy(r, n=8):
    """Storage beside the benches. What a bench no longer needs went to one chest ninety tiles off, and for hours the carriers did nothing else (48:40)."""
    r.lua("local c=game.surfaces.nauvis.find_entities_filtered{name='storage-chest',position={9.5,11.5},radius=.6}[1] if c then c.storage_filter='logistic-robot' end rcon.print(1)")
    no = power.taken(r, 60, -20, 110, 20); S = Sheet2()
    for x, y in [(86, y) for y in range(8, 15)] + [(76, y) for y in range(-6, 6)] + [(65, y) for y in range(-5, 5)]:
        if (x, y) not in no and len(S.e) < n: S.tile("storage-chest", x, y)
    r.lay(S, "storage by the benches")
def beads(S, no, start, run, groups, n=2):
    """A pipe under everything from start along run (corner points), and in it, at the given places, n flame turrets that face outwards.
    groups: {leg number: [coordinate along the leg]}; the turrets of a leg face away from the house: west for a leg going up or down, south for one going across."""
    pts = [start] + run
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        up = a[0] == b[0]; q = 1 if up else 0; s = 1 if b[q] > a[q] else -1; at = a
        for c in sorted(groups.get(i, []), key=lambda c: s * c):
            for off in range(0, 14):                                    # the nearest free ground
                lo = c + off * (1 if off % 2 else -1) // 1; line = a[1 - q]; cells = {((line - k, lo + j) if up else (lo + j, line + k)) for j in range(2 * n) for k in range(3)}; ends = [(line, lo - 1), (line, lo + 2 * n)] if up else [(lo - 1, line), (lo + 2 * n, line)]
                if not (cells | set(ends)) & no and not {(x + dx, y + dy) for x, y in ends for dx, dy in ((0, 0),)} & no: break
            else: print("no ground for fire at", i, c); continue
            for j in range(n):
                if up: S.put("flamethrower-turret", line - .5, lo + 2 * j + 1, 12)
                else: S.put("flamethrower-turret", lo + 2 * j + 1, line + 1.5, 8)
            near, far = (ends if s > 0 else ends[::-1]); power.deep(S, no | cells, at, near); at = far; S.tile("pipe", *far); no |= cells
        if i < len(pts) - 2 or not groups.get(i): power.deep(S, no, at, b)
    return S
def ring21(r):
    no = power.taken(r, -75, -60, 215, 100); S = Sheet2()
    beads(S, no, (62, 60), [(62, 75), (-46, 75), (-46, -34)], {1: [36, 4, -30], 2: [44, 18, -4, -30]}); beads(S, no, (63, 75), [(192, 75)], {0: [80, 108, 136, 164, 186]}); return S
def fire(r, sp, w, g):
    tidy(r); w.want = {"military-science-pack": 60, "storage-chest": 8, "pipe-to-ground": 20}; w.until(lambda: r.known("flamethrower"), "flamethrower turrets known", limit=150 * MIN, hook=HOOK(g)); r.save("s21a")
def lay21(r, sp, w, g):
    """The pipe first, whole: a turret that has no crude is a wall that bites nobody."""
    S = ring21(r) if r.lua("rcon.print(game.surfaces.nauvis.count_entities_filtered{name=\"flamethrower-turret\"})") == "0" else None
    if S: r.say("the ring of fire wants", dict(bill(S))); r.lay(S, "the ring of fire")
    left = lambda: {k: v for k, v in bill_of_ghosts(r, -75, -60, 215, 100).items() if k in ("pipe", "pipe-to-ground", "flamethrower-turret")}
    w.want = {k: v for k, v in left().items() if k != "flamethrower-turret"}; w.until(lambda: not any(k[:4] == "pipe" for k in left()), "the pipe is whole", limit=60 * MIN, hook=HOOK(g))
    w.want = {**left(), "military-science-pack": 60, "laser-turret": 6}; w.until(lambda: not left(), "the ring burns", limit=100 * MIN, hook=HOOK(g)); r.save("s21b")
if __name__ == "__main__":
    r, sp, w, g = begin21(sys.argv[1]); a = sys.argv[2]
    if a == "fire": fire(r, sp, w, g); a = "ring"
    if a == "ring": lay21(r, sp, w, g); a = "iron"
    if a == "iron": iron(r, sp, w, g)
