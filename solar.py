"""solar.py: sun for a base whose coal ran out (48 h). Blocks of 18 x 18 about a substation: 32 panels and 8 accumulators each (`P`), or 80 accumulators (`A`); laid by hand inside the southern turret line, x 96..150, y 67..103.
`out/solar_link.fkp` (by hand) ties the first two substations to the base's big pole at (131,75): ghosts of poles string nothing by themselves, and for an hour the field charged only itself. out/solar_K.fkp, one file a block, so that few builders get a whole block at a time."""
import json, sys
def block(cx, cy, kind):
    "cx, cy: the cell right-below the centre"
    x0, y0 = cx - 9, cy - 9; out = [("substation", cx, cy)]; core = {(cx + a, cy + b) for a in (-1, 0) for b in (-1, 0)}
    if kind == "P":
        for i in range(6):
            for j in range(6):
                if i in (2, 3) and j in (2, 3): continue
                if not {(x0 + 3 * i + a, y0 + 3 * j + b) for a in (0, 1, 2) for b in (0, 1, 2)} & HARD: out.append(("solar-panel", x0 + 3 * i + 1, y0 + 3 * j + 1))
        for i in range(3):
            for j in range(3):
                if (i, j) != (1, 1): out.append(("accumulator", cx - 3 + 2 * i + 1, cy - 3 + 2 * j + 1))
    else:
        for i in range(9):
            for j in range(9):
                if (i, j) != (4, 4) and not {(x0 + 2 * i + a, y0 + 2 * j + b) for a in (0, 1) for b in (0, 1)} & HARD: out.append(("accumulator", x0 + 2 * i + 1, y0 + 2 * j + 1))
    return out
HARD = {(130, 74), (131, 74), (130, 75), (131, 75), (140, 103), (141, 103), (140, 104), (141, 104), (132, 103), (180, 75), (180, 76), (180, 86), (180, 87), (180, 97), (180, 98), (180, 108), (180, 109), (180, 117), (180, 118)}                  # the big pole of the oil line, which the field hangs on
BLOCKS = [("P", 105, 76), ("P", 105, 94), ("P", 123, 94), ("A", 123, 76), ("P", 141, 76), ("P", 141, 94), ("P", 105, 112), ("P", 123, 112), ("P", 141, 112), ("P", 159, 94), ("P", 159, 76), ("A", 159, 112), ("P", 177, 94), ("P", 177, 76), ("A", 177, 112), ("P", 195, 94), ("P", 195, 76)]
if __name__ == "__main__":
    J = lambda v: "'" + json.dumps(v, separators=(",", ":")) + "'"
    for k, (kind, x, y) in enumerate(BLOCKS):
        L = [f"fkp 3 solar_{k}"]
        for n, (name, a, b) in enumerate(block(x, y, kind)): L.append(f"e s/{n} {name} {a},{b}" )
        up = {(105, 94): (105, 76), (123, 94): (105, 94), (141, 76): (123, 76), (141, 94): (123, 94), (105, 112): (105, 94), (123, 112): (123, 94), (141, 112): (141, 94), (159, 94): (141, 94), (159, 76): (141, 76), (159, 112): (141, 112), (177, 94): (159, 94), (177, 76): (159, 76), (177, 112): (159, 112), (195, 94): (177, 94), (195, 76): (177, 76)}.get((x, y))
        if up: L += ["w 0 copper s/0 s/up", f"e s/up substation {up[0]},{up[1]}"]
        open(f"out/solar_{k}.fkp", "w").write("\n".join(L) + "\n"); print(k, kind, len(L) - 1)
