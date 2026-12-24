"""What joins the chemistry, the space works and the silo to what stands: labs, roboports, belts, the acid pipe, the silo itself."""
from works import *
from run import SEC
def more_labs():
    """Nine more labs, each fed by a hand from the lab before it."""
    S = Sheet2()
    for x in (1, 5, 9, 13, 17): S.tile("lab", x, 22); S.tile("inserter", x, 25, 8)
    for x in (5, 9, 13, 17):
        S.tile("inserter", x, 29, 0); S.tile("lab", x, 30)
    S.chain(MP, [(20, 26), (20, 31), (16, 32), (12, 32), (8, 32)]); return S
def upipe(S, *pts):
    """A pipe under everything: pairs of pipe-to-ground along straight legs, a plain pipe at each corner."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx = (x1 > x0) - (x1 < x0); dy = (y1 > y0) - (y1 < y0); n = abs(x1 - x0) + abs(y1 - y0); S.tile("pipe", x0, y0); S.tile("pipe", x1, y1); i = 1
        f = {(0, -1): 0, (1, 0): 4, (0, 1): 8, (-1, 0): 12}[dx, dy]                                    # a pipe-to-ground faces its open end
        while i < n:
            j = min(i + 10, n - 1)
            if j <= i: S.tile("pipe", x0 + dx * i, y0 + dy * i); break
            S.tile("pipe-to-ground", x0 + dx * i, y0 + dy * i, (f + 8) % 16); S.tile("pipe-to-ground", x0 + dx * j, y0 + dy * j, f); i = j + 1
def under(S, x0, y0, x1, y1, d): S._one("underground-belt", x0, y0, d); S.e[next(k for k in S.e if k[0] == "underground-belt" and k[1:3] == (x0 + .5, y0 + .5))]["type"] = "input"; S.tile("underground-belt", x1, y1, d, type="output")
def ports():
    S = Sheet2(); S.put("roboport", 70, -44); S.put("roboport", 120, -64); S.put("roboport", 144, 8); S.chain(MP, [(137, 14), (141, 10)])
    for y in (-34, -20): S.tile("inserter", 90, y, 4); S.tile("passive-provider-chest", 89, y, bar=9)          # circuits and cable of the blue works for the robots
    S.chain(MP, [(96, -32), (90, -31)]); S.chain(MP, [(96, -21), (90, -22)])
    k = S.chain(MP, [(118, -34), (118, -41), (117, -47), (110, -51), (110, -58), (117, -61)]); S.chain(MP, [(81, -12), (80, -20), (80, -28), (80, -36), (79, -44), (72, -46)])
    S.chain(MP, [(92, -73), (84, -72), (79, -66), (71, -69), (63, -67), (57, -66)]); S.chain(MP, [(63, -67), (70, -62), (71, -54), (72, -46)]); return S
SPLITS = [(132, 11, 4), (156, 4, 4), (165, 4, 4)]
def packs_hook():
    """Red and green packs (packs.fk): iron off the row to Load, copper off the column to the space works, robots for what it makes."""
    S = Sheet2(); S.belt((166, 4), (166, 3)); S._one("transport-belt", 159, -30, 4); S._one("transport-belt", 160, -30, 4)
    S.put("roboport", 163, -44); S.chain(MP, [(143, -43), (151, -44), (160, -44), (166, -42), (173, -39)]); return S
def feeds():
    S = Sheet2(); S.belt((157, 4), (157, -47))                                                           # iron
    S.belt((133, 12), (151, 12)); under(S, 152, 12, 156, 12, 4); S.belt((157, 12), (158, 12), (158, 7)); under(S, 158, 6, 158, 3, 0); S.belt((158, 2), (158, -47)); S.splitter(158, -29, 0)   # copper
    S.tile("long-handed-inserter", 76, -9, 4); S.belt((74, -9), (74, -56)); S._one("transport-belt", 74, -56, 4); under(S, 75, -56, 77, -56, 4); S.belt((78, -56), (79, -56))                     # steel
    S.tile("fast-inserter", 77, -12, 4); S.belt((76, -12), (76, -70), (79, -70))                        # plastic
    upipe(S, (57, -26), (70, -26), (70, -50), (79, -50))                                                # acid
    S._one("transport-belt", 79, -68, 12); S._one("transport-belt", 78, -68, 12); under(S, 77, -68, 75, -68, 12); S.belt((74, -68), (60, -68))
    S.tile("fast-inserter", 59, -68, 4, use_filters=True, filters=[{"index": 1, "name": "processing-unit", "quality": "normal", "comparator": "="}]); S.tile("passive-provider-chest", 58, -68, bar=4)
    S.belt((57, -44), (58, -44), (58, -61)); S.chain(MP, [(77, -14), (81, -12), (77, -8)]); return S
def filters(r):
    """Two things in one requester chest need a filter on every hand that empties it: the acid's hand had taken coal and jammed its belt since hour 21."""
    r.say("filters", r.lua("""local S=game.surfaces.nauvis local n=0 for _,p in pairs{{31.5,-13.5,'iron-plate'},{27.5,-13.5,'coal'}} do local e=S.find_entities_filtered{type='inserter',position={p[1],p[2]},radius=0.4}[1] if e then e.use_filters=true e.inserter_filter_mode='whitelist' e.set_filter(1,p[3]) n=n+1 end end rcon.print(n)"""))
    r.decon(33, -15, 33, -14, ["transport-belt"]); r.decon(31, -14, 31, -14, ["long-handed-inserter"]); r.go(20 * SEC); S = Sheet2(); S._one("transport-belt", 33, -14, 0); S._one("transport-belt", 33, -15, 0)
    S.tile("long-handed-inserter", 31, -14, 12, use_filters=True, filters=[{"index": 1, "name": "iron-plate", "quality": "normal", "comparator": "="}]); r.lay(S, "a hand that takes only iron")
def cracker(no):
    """Light oil to gas. Without it the light oil tank fills, both refineries stop, and with them plastic, sulfur and acid."""
    from power import deep
    S = Sheet2(); S.tile("chemical-plant", 14, -37, 0, recipe="light-oil-cracking")
    deep(S, no, (3, -45), (14, -45)); S.tile("pipe-to-ground", 14, -44, 0); S.tile("pipe-to-ground", 14, -38, 8)          # water
    for p in [(15, y) for y in range(-43, -38)] + [(16, -39), (16, -38)]: S.tile("pipe", *p)                             # light oil
    deep(S, no, (14, -34), (14, -27), (17, -27)); S.chain(MP, [(22, -32), (17, -34)]); return S                          # gas
def explosives():
    """A plant beside the chemistry's requester chest (coal, sulfur): explosives for the spider's rockets."""
    S = Sheet2(); S.tile("inserter", 29, -13, 0); S.tile("chemical-plant", 28, -12, 8, recipe="explosives");
    upipe(S, (33, -22), (36, -22), (36, -9), (30, -9))                                                  # water, from the acid plant's
    S.tile("inserter", 31, -11, 12); S.tile("passive-provider-chest", 32, -11, bar=6); S.chain(MP, [(31, -17), (30, -13)]); return S
def to_silo(r):
    """The missing link: processing units and low density structures leave the space works at (80,-52), the silo's hands wait at the belt on row -68."""
    r.decon(79, -68, 79, -68, ["transport-belt"]); r.go(15 * SEC); S = Sheet2(); S.belt((79, -52), (78, -52), (78, -54)); S._one("transport-belt", 78, -54, 0); under(S, 78, -55, 78, -57, 0); S.belt((78, -58), (78, -67)); S._one("transport-belt", 78, -67, 0)
    r.lay(S, "the link to the silo")
def silo():
    S = Sheet2(); S.tile("rocket-silo", 60, -66)
    for x in (61, 62, 64, 65): S.tile("fast-inserter", x, -67, 0)
    for y in (-61, -62): S.tile("fast-inserter", 59, y, 12)
    S.chain(MP, [(57, -66), (57, -60)]); return S
if __name__ == "__main__":
    A = Sheet2(); [A.merge(f()) for f in (more_labs, ports, feeds, silo, packs_hook)]; print(clashes(A)); print(A.bill())
    from fk.api import read_layout, Catalog
    cat = Catalog.load(); taken = {}
    for n in ("blue", "space", "chem", "packs"):
        L = read_layout(f"out/{n}.fkp")
        for e in L.entities.values():
            for q in L.cells(cat, e): taken[tuple(q)[:2]] = n + " " + e.name
    print([(k, taken[c]) for k in A.e for c in tiles(*k) if c in taken and "pole" not in k[0]][:12])
