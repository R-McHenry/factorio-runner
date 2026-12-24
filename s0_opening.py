"""Stage 0, from the kit: its reactor; roboports to the three near fields; burner drills that drop into furnaces; three benches."""
from run import *
BENCH = [(-16 + 7 * c, 8 + 3 * q) for q in range(5) for c in range(2)]
IRON = [(-24, 73), (-20, 73), (-16, 73), (-12, 73), (-8, 73)]; COPPER = [(-46, 27), (-42, 27)]; COAL = [(46, 49), (50, 49)]
def pit(S, x, y):
    """A burner drill facing south on tiles x..x+1, y..y+1, its furnace under it, then a hand and a storage chest."""
    S.tile("burner-mining-drill", x, y, 8); S.tile("stone-furnace", x, y + 2); S.tile("inserter", x, y + 4, 0); S.tile("storage-chest", x, y + 5)
def coalpit(S, x, y): S.tile("burner-mining-drill", x, y, 8); S.tile("storage-chest", x + 1, y + 2)
def link(S, x, y, a):
    """A wire from pole a to a pole that stands on tile x, y already: the pole is drawn again in its place."""
    S.wire(S.tile("medium-electric-pole", x, y), a)
MP = "medium-electric-pole"
def benches(r): return Benches(r, BENCH)
PITS = IRON + COPPER
def fuel(r, drills=10, furnaces=5):
    """Orders coal into every burner machine of the pits."""
    for x, y in PITS: r.carry(x, y, "coal", drills, "burner-mining-drill"); r.carry(x, y + 2, "coal", furnaces, "stone-furnace")
    for x, y in COAL: r.carry(x, y, "coal", drills, "burner-mining-drill")
def plant(r): return r.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type={'reactor','roboport'}}) do o[#o+1]=e.name..' '..math.floor(e.temperature or 0)..'C '..math.floor(e.energy/1e6)..'MJ' end rcon.print(table.concat(o,', '))")
def labs(S, n):
    """A requester chest at -1,27 and labs in a row to both sides, each handing packs to the next."""
    S.tile("requester-chest", -1, 27, request_filters=dict(sections=[dict(index=1, filters=[dict(index=i + 1, name=p, quality="normal", comparator="=", count=12) for i, p in enumerate(("automation-science-pack", "logistic-science-pack"))])]))
    for i in range(n):
        q = i // 2
        if i % 2 == 0: S.tile("inserter", 4 * q, 27, 12); S.tile("lab", 1 + 4 * q, 26)
        else: S.tile("inserter", -2 - 4 * q, 27, 4); S.tile("lab", -5 - 4 * q, 26)
    return S
def main(r):
    r.paste("out/plant.fkp")
    S = Sheet2()
    rows = [S.chain(MP, [(-4, y), (-11, y), (-15, y)]) for y in (10, 16, 22)]
    S.wire(rows[0][0], rows[1][0]); S.wire(rows[1][0], rows[2][0]); link(S, -4, 5, rows[0][0])
    r.lay(S, "bench poles")
    B = benches(r)
    for i in range(3): r.lay(B.sheet(i), f"bench {i}")
    r.built("plant and benches"); r.go(60)
    B.set(0, "stone-furnace", 9); B.set(1, "iron-gear-wheel", 40); B.set(2, "copper-cable", 60)
    r.wait(lambda: r.stock("iron-gear-wheel") >= 40, "gears"); B.set(1, "electronic-circuit", 30)
    r.go(4.5 * MIN); r.say("power", plant(r))
    S = Sheet2()                                                 # the three ports and the poles to them
    a = S.chain(MP, [(-24, 10), (-33, 10), (-38, 13)]); link(S, -15, 10, a[0]); S.put("roboport", -40, 10)
    b = S.chain(MP, [(-4, 31), (-4, 40), (-4, 49), (-6, 56)]); link(S, -4, 22, b[0]); S.put("roboport", -8, 56)
    c = S.chain(MP, [(21, 26), (21, 35), (24, 43), (27, 50)]); link(S, 21, 17, c[0]); S.put("roboport", 30, 50)
    r.lay(S, "three ports"); r.built("three ports")
    S = Sheet2()
    d = S.chain(MP, [(-6, 65), (-6, 73), (-10, 77), (-18, 77), (-22, 77)]); link(S, -6, 56, d[0])
    e = S.chain(MP, [(-41, 20), (-44, 25), (-44, 31)]); link(S, -38, 13, e[0])
    for p in PITS: pit(S, *p)
    for p in COAL: coalpit(S, *p)
    r.lay(S, "pits"); r.built("pits", limit=5 * MIN); fuel(r)
    # a lab, ten red packs, automation
    B.set(0, "transport-belt", 220); B.set(2, "iron-gear-wheel", 20); r.wait(lambda: r.stock("electronic-circuit") >= 20, "circuits")
    B.set(0, "lab", 1); r.wait(lambda: r.stock("lab") >= 1, "first lab"); r.lay(labs(Sheet2(), 1), "lab 1")
    L = Sheet2(); l = L.chain(MP, [(-2, 25), (4, 25), (10, 25)]); L.wire(l[0], L.tile(MP, -8, 25)); link(L, -4, 22, l[0]); r.lay(L, "lab poles")
    B.set(0, "automation-science-pack", 10); r.go(30 * SEC); r.research("automation", "electric-mining-drill", "logistics", "steel-processing", "logistic-science-pack")
    r.wait(lambda: r.known("automation"), "automation")
    # eight benches in all
    B.set(1, "electronic-circuit", 40); B.set(2, "iron-gear-wheel", 40)
    for i in range(3, 8):
        B.set(0, "assembling-machine-1", 1); r.wait(lambda: r.stock("assembling-machine-1") >= 1, f"machine {i}"); r.lay(B.sheet(i), f"bench {i}")
        if i == 3: r.built("bench 3"); B.set(3, "copper-cable", 60)
        if i == 4: r.built("bench 4"); B.set(4, "automation-science-pack", 20); fuel(r)
    r.built("benches"); return B
if __name__ == "__main__":
    r = Run()
    if r.tick > 100: r.g.load("start")
    main(r); r.save("s0"); r.say(r.stock())
