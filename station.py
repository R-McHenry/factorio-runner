"""station.py: the first platform, over Nauvis: white packs. The hub is the ledger: one red wire from it says what it holds, and every crusher, collector, furnace, bench and hand is gated by it.
The places are those of the toolkit's own Lantern (spine/lantern.fk); the gates are this run's."""
from led import *
C = {"metallic": 3, "carbonic": 6, "oxide": 8}
F = lambda i: dict(use_filters=True, filters=[{"index": 1, "name": i, "quality": "normal", "comparator": "="}])
def station(more=False):
    w = World(); st = "station"
    with w.stage(st):
        for x, y in ((-2, -5), (1, -5), (-2, 4), (1, 4), (4, 0), (-5, -1), (5, 4), (-5, 4), (4, -5), (-5, -5), (0, 8)): w.pole(x, y, "hub")
        for x, y in ((-6, -7), (5, -7), (-9, -7), (8, -7), (-6, 6), (-9, 6), (6, 6), (9, 6), (-2, 9), (2, 9)): w.put("solar-panel", x, y)
        for x, ch, out, n in ((-3, "metallic", "iron-ore", 100), (0, "carbonic", "carbon", 100), (3, "oxide", "ice", 100)):
            c = dict(on=(out, "<", n), wire="red:hub"); w.put("crusher", x, -7, recipe=ch + "-asteroid-crushing", **c); w.put("inserter", x - 1, -5, "S", **F(ch + "-asteroid-chunk"), **c); w.put("inserter", x, -5, "N")
        for x in (-3, 0):
            c = dict(on=("space-science-pack", "<", 1000), wire="red:hub"); w.put("assembling-machine-2", x, 6, recipe="space-science-pack", **c); w.put("inserter", x - 1, 4, "N", **c); w.put("inserter", x, 4, "S")
        w.put("electric-furnace", 3, 6, on=("iron-plate", "<", 100), wire="red:hub"); w.put("inserter", 2, 4, "N", **F("iron-ore"), on=("iron-plate", "<", 100), wire="red:hub"); w.put("inserter", 3, 4, "S")
        for x, y, d, ch in ((4, -3, "E", "metallic"), (4, 2, "E", "carbonic"), (-5, -3, "W", "oxide"), (-5, 2, "W", "oxide")):
            i = ch + "-asteroid-chunk"; c = dict(on=(i, "<", C[ch]), wire="red:hub")
            w.put("asteroid-collector", x + (2 if d == "E" else -2), y, d, **{"chunk-filter": [i]}, **c); w.put("inserter", x, y, d, **F(i), **c)
    return w
def floor(w, name):
    cells = set(w.at) | {(x, y) for x in range(-5, 5) for y in range(-5, 5)}
    X = [c[0] for c in cells]; Y = [c[1] for c in cells]; box = (min(X) - 1, min(Y) - 1, max(X) + 1, max(Y) + 1)
    out, todo = set(), [(box[0], box[1])]                             # the open space, by the way in from the edge; what it does not reach is a hole, and the hub floors no ring round a hole
    while todo:
        c = todo.pop()
        if c in out or c in cells or not (box[0] <= c[0] <= box[2] and box[1] <= c[1] <= box[3]): continue
        out.add(c); todo += [(c[0] + a, c[1] + b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    full = sorted((x, y) for x in range(box[0], box[2] + 1) for y in range(box[1], box[3] + 1) if (x, y) not in out)
    open(f"lua/{name}_floor.lua", "w").write("-- foundation as tile ghosts, before the paste (written by station.py): surface=platform-N\nlocal s,n=game.surfaces[ARGS.kv.surface],0 for _,c in ipairs{" + ",".join("{%d,%d}" % c for c in full) +
        """} do if s.get_tile(c[1],c[2]).name=="empty-space" then s.create_entity{name="tile-ghost",inner_name="space-platform-foundation",position={c[1]+.5,c[2]+.5},force="player"} n=n+1 end end rcon.print(n.." floor ghosts")\n"""); return len(full)
if __name__ == "__main__":
    w = station(); w.write(); print(w.bill("station"), "floor", floor(w, "station"))
