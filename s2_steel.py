"""Stage 2: the burner pits go; steel; stone; nine labs; red and green packs from benches of four."""
from s1_plates import *
QUAD = [(27, 5), (27, 16)]                          # requester tiles
def steel():
    S = Sheet2(); S.belt((-19, 32), (4, 32), (4, 35))
    S.belt((4, 36), (28, 36)); a = half_row(S, 5, 36, 12, False, step=1); S.belt((5, 41), (28, 41)); link(S, 21, 35, a[2])
    S.tile("fast-inserter", 29, 41, 12); S.tile("storage-chest", 30, 41); S.wire(S.tile(MP, 29, 40), a[-1])
    S.belt((4, 46), (4, 37)); return S
def stone():
    S = Sheet2(); S.put("roboport", 52, 0); p = S.chain(MP, [(24, 9), (33, 9), (41, 6), (49, 3), (54, -4), (60, -10), (66, -14)]); link(S, 21, 13, p[0])
    for x, y in ((62, -14), (68, -14)):
        S.tile("electric-mining-drill", x - 1, y - 4, 8); S.tile("storage-chest", x, y - 1)
        S.tile("electric-mining-drill", x - 1, y + 1, 0) if False else None
    return S
def morelabs(n=9):
    S = labs(Sheet2(), n); p = [S.tile(MP, x, 25) for x in (-14, 16)]; link(S, -8, 25, p[0]); link(S, 10, 25, p[1]); return S
def quads():
    S = Sheet2(); a = quad(S, *QUAD[0]); b = quad(S, *QUAD[1]); link(S, 21, 13, b[1]); S.wire(a[1], S.tile(MP, 24, 9)); return S
def check2():
    T = Sheet2(); [T.merge(f()) for f in (steel, stone, morelabs, quads)]
    A = Sheet2(); [A.merge(f()) for f in (coal, iron_mine, lambda: iron_smelter("frame"), lambda: iron_smelter("a"), lambda: iron_smelter("b"), copper)]
    print("clashes", clashes(T), T.bill()); 
    c = clashes(T, {t for k in A.e if k not in T.e for t in tiles(*k)}); print("with stage 1", c[:12])
    for a, _, b, _ in T.wires:
        d = ((a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2) ** .5
        if d > 9: print("wire too long", a, b, d)
AGENDA = "electric-mining-drill logistics steel-processing logistic-science-pack gun-turret fast-inserter stone-wall engine automation-2 logistics-2 railway automated-rail-transportation circuit-network electric-energy-distribution-1 advanced-material-processing radar military military-2 research-speed-1".split()
BP = ["requester-chest", "inserter", "assembling-machine-1", "passive-provider-chest"]
def drop_bench(r, i): x, y = BENCH[i]; r.decon(x, y, x + 6, y + 2, BP)
def main(r):
    B = benches(r); Q = Quads(r, QUAD); r.agenda = list(AGENDA)
    for x, y in PITS: r.decon(x, y, x + 1, y + 5)
    for x, y in COAL: r.decon(x, y, x + 1, y + 2)
    drop_bench(r, 4); drop_bench(r, 7)
    B.set(0, "lab", 8); B.set(1, "electronic-circuit", 120); B.set(3, "copper-cable", 200); B.set(2, "iron-gear-wheel", 200); B.set(5, "transport-belt", 150); B.set(6, "inserter", 60)
    r.lay(stone(), "stone"); S = Sheet2(); quad(S, *QUAD[0]); r.lay(S, "red quad"); r.lay(steel(), "steel"); r.splice((-20, 31, 4), (5, 46, 12)); r.lay(quads(), "quads"); r.lay(morelabs(), "labs")
    r.wait(lambda: r.stock("lab") >= 2 and r.stock("stone") >= 60, "stone", limit=20 * MIN); B.set(0, "stone-furnace", 13)
    r.wait(lambda: r.ghosts().get("stone-furnace", 0) == 0, "steel furnaces", limit=30 * MIN)
    B.set(0, "assembling-machine-1", 6); r.go(3 * MIN); Q.set(0, "automation-science-pack", 80); r.wait(lambda: r.ghosts().get("assembling-machine-1", 0) == 0, "machines", limit=30 * MIN)
    B.set(0, "lab", 8); r.built("stage 2", limit=60 * MIN); B.set(0, "iron-gear-wheel", 300)
    Q.set(0, "automation-science-pack", 80)
    r.wait(lambda: r.known("logistic-science-pack"), "green packs known", limit=60 * MIN); Q.set(1, "logistic-science-pack", 80)
    return B, Q
if __name__ == "__main__":
    check2(); r = Run(); r.load("s1"); main(r); r.save("s2"); r.say(r.stock())
