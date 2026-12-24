"""Stage 7: the camp on Vulcanus, built by the kit's spider out of what the raft brings down."""
import isle, re
from isle import *
L = open(os.path.join(HERE, "map", "vulcanus.txt")).read().split("\n"); X0, Y0 = map(int, L[0].split())
hard, rock, calc = set(), set(), set()
for j, r in enumerate(L[1:]):
    for i, c in enumerate(r):
        if c in "~^": hard.add((X0 + i, Y0 + j))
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
    d.put("c", C, 153, 45); H(152, 45, "E"); H(148, 45, "E"); d.put("c", C, 147, 45); H(146, 45, "E"); H(142, 45, "E"); d.put("c", C, 141, 45)      # ore and carbon > carbide > foundries
    H(136, 45, "W"); d.put("c", C, 135, 45)                             # barrels
    for x in (150, 147, 144, 141, 138, 135): d.put("c", "solar-panel", x, 41)
    lay = camp("camp.fk", "vp_", d, (98, -40, 177, 72)); hit = cells(lay) & rock; print("on rocks:", sorted(hit)[:12])
    lay = poles(lay, "vc", keep=rect(103, -35, 105, -33)); save(lay, "camp"); write_layout(lay, os.path.join(OUT, "world_camp.fkp"))
