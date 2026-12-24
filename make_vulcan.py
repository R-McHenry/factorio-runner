"""Stage 7: the camp on Vulcanus, built by the kit's spider out of what the raft brings down."""
import isle, re
from isle import *
L = open(os.path.join(HERE, "map", "vulcanus.txt")).read().split("\n"); X0, Y0 = map(int, L[0].split())
hard, rock, calc = set(), set(), set()
for j, r in enumerate(L[1:]):
    for i, c in enumerate(r):
        if c == "~": hard.add((X0 + i, Y0 + j))
        elif c == "^": hard |= {(X0 + i + a, Y0 + j + b) for a in (-1, 0, 1) for b in (-1, 0, 1)}      # a cliff refuses the cell beside it too
        elif c in "ra": rock.add((X0 + i, Y0 + j))
        elif c == "s": calc.add((X0 + i, Y0 + j))
def on_vulcanus(): isle.HARD, isle.ROCKS, isle.RESERVED = frozenset(hard), frozenset(rock), frozenset()
def poles(lay, stage, keep=(), also=()):
    c = place_poles(lay, pole="medium-electric-pole", standing=[k for k, e in lay.entities.items() if is_pole(e)], keep_off=frozenset(hard | rock | set(keep)))
    for f in c.findings: print("   ", "warn" if f.warning else "POLE", f.code, f.where, f.msg[:200])
    return merge(lay, flat(c.layout, stage + "_"))
def camp(src, pre, dr, window):
    on_vulcanus(); hand = dr.layout(); pipes = routed(src, pre, hand, window=window, hands=("inserter",), reserve=False)
    if c := cells(hand) & cells(pipes): print("  CLASH", sorted(c)[:8])
    if c := (cells(hand) | cells(pipes)) & hard: print("  IN LAVA OR CLIFF", sorted(c)[:8])
    return merge(hand, pipes)
if __name__ == "__main__":
    C = "steel-chest"; d = Draw("v_"); H = lambda x, y, f: d.put("c", "inserter", x, y, f)
    for x, f in ((170, "W"), (166, "E")): d.put("c", "electric-mining-drill", x, 70, f, "resource=calcite")
    for y in range(71, 53, -1): d.put("c", "transport-belt", 168, y, "N")
    H(169, 62, "W"); H(167, 55, "E")                                   # calcite for the melt and for the steam
    H(172, 59, "S"); d.put("c", C, 172, 58); H(160, 62, "E"); d.put("c", C, 159, 62)      # stone; plates
    d.put("c", C, 153, 45); H(152, 45, "E"); H(148, 45, "E"); d.put("c", C, 147, 45); H(146, 45, "E"); H(142, 45, "E"); d.put("c", "storage-chest", 141, 45)      # ore and carbon > carbide > foundries
    H(136, 45, "W"); d.put("c", C, 135, 45)                             # barrels
    for x, y in ((144, 41), (141, 41), (138, 41)): d.put("c", "solar-panel", x, y)
    # the acid's trunk: undergrounds end to end from the geyser, south and then east; the router joins its end to the camp
    d.put("c", "pumpjack", 104, -35, "S"); bad = hard | rock
    def run(a, b, along):      # along: +1 step on y ("S") or x ("E"), pairs as long as they reach, ends on free ground
        cell = (lambda k: (a[0], k)) if along == "S" else (lambda k: (k, a[1])); k, end = (a[1], b[1]) if along == "S" else (a[0], b[0]); back, on = ("N", "S") if along == "S" else ("W", "E")
        while k <= end:
            j = next((j for j in range(min(k + 10, end), k, -1) if cell(j) not in bad and (j == end or cell(j + 1) not in bad)), None)
            if j is None: assert k == end; d.put("c", "pipe", *cell(k)); return
            d.put("c", "pipe-to-ground", *cell(k), back); d.put("c", "pipe-to-ground", *cell(j), on); k = j + 1
    keep_ = len(d.parts["c"])
    for row in range(33, 20, -1):      # the first row the eastward run can take
        try:
            assert not any((x, row) in bad for x in (103, 104, 147, 148)) and (103, row - 1) not in bad; d.put("c", "pipe", 103, -33); run((103, -32), (103, row - 1), "S"); d.put("c", "pipe", 103, row); run((104, row), (147, row), "E")
            for y in range(row, 34): d.put("c", "pipe", 148, y)
            print("acid along y =", row); break
        except AssertionError: del d.parts["c"][keep_:]
    d.put("c", "roboport", 136, 37); d.put("c", "storage-chest", 139, 36)      # the camp's own robots set the foundries, out of the chest they come into
    lay = camp("camp.fk", "vp_", d, (132, 34, 177, 72)); hit = cells(lay) & rock; print("on rocks:", sorted(hit)[:12])
    jack = {k for k, e in lay.entities.items() if e.name == "pumpjack"}; rest = poles(only(lay, set(lay.entities) - jack), "vc", keep=rect(98, -40, 110, -31))
    # the pumpjack lives on panels of its own, on no other wire: acid makes the steam, so a grid that sags would stop the acid and never come back (the town's bench did that)
    j = Draw("vj_"); j.put("c", "medium-electric-pole", 102, -35)
    for y in (-38, -35, -32): j.put("c", "solar-panel", 100, y)
    lay = merge(merge(rest, only(lay, jack)), j.layout()); print("jack in hard:", sorted(cells(j.layout()) & hard)); up = {k for k, e in lay.entities.items() if min(tuple(c)[1] for c in lay.cells(CAT, e)) < 20}      # a paste is refused whole when its bounding box holds a chunk nobody has seen
    save(only(lay, up), "camp_well"); save(only(lay, set(lay.entities) - up), "camp"); write_layout(lay, os.path.join(OUT, "world_camp.fkp"))
