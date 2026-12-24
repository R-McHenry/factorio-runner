"""s20: Wren, the ship for space science: Ember's plan with her engines in it from the first, a magazine press fed with iron plates (a rocket lifts 1,000 plates,
which is 250 magazines, against 100 magazines made on the ground), six turrets, spare parts in the hub. She presses, makes packs and flies."""
import json, lib
from lib import *
PI = "piercing-rounds-magazine"; P, C, M, Q = "space-science-pack", "carbonic-asteroid-chunk", "firearm-magazine", "metallic-asteroid-chunk"
if __name__ == "__main__":
    keep = dict(lib.POLES); lib.POLES.clear()
    L = Lay("wren"); wired = []
    def hand(x, y, frm, sig=None, n=0, cmp="<", **at):
        k = L.ins(x, y, frm, **({**at, **when(sig, n, cmp)} if sig else at))
        if sig: wired.append(k)
    # the bow: two collectors feed their crushers straight, the crushers give to the hub; the press beside them
    for x, hx, bx, chunk, rec, sig, n in ((-1, -2, -2, Q, "metallic-asteroid-crushing", "iron-ore", 200), (1, 1, 1, C, "carbonic-asteroid-crushing", "carbon", 100)):
        L.add("crusher", x, -7, recipe=rec); L.add("asteroid-collector", bx, -11, **{"chunk-filter": json.dumps([chunk])})
        hand(-2 if x < 0 else 0, -9, "N", sig, n, only=chunk); hand(hx, -5, "S", sig, n, only=chunk); hand(hx + (1 if x < 0 else -1), -5, "N", kind="fast-inserter" if x < 0 else INS)
    L.add(A2, -4, -7, recipe=M); hand(-4, -5, "S", M, 1600, kind="fast-inserter", only="iron-plate"); hand(-3, -5, "N")
    # rounds from the hub on a belt to the bow: four guns on each side of the collectors
    hand(3, -5, "S", kind="fast-inserter", only=[PI, M]); L.belt((3, -6), (3, -7)); L.add("splitter", 3, -8, "N"); L.belt((2, -9), (2, -9)) if False else L.add(BELT, 2, -9, "W")
    L.add("underground-belt", 1, -9, "W", type="input"); L.add("underground-belt", -3, -9, "W", type="output"); L.belt((3, -9), (10, -9)); L.belt((-4, -9), (-11, -9))
    for x in (4, 6, 8, 10, -5, -7, -9, -11): L.tl("gun-turret", x, -12); hand(x, -10, "S")
    L.add("electric-furnace", 6, -3); hand(4, -3, "W", "iron-plate", 400, only="iron-ore"); hand(4, -2, "E")
    L.add("electric-furnace", -7, -3); hand(-5, -3, "E", "iron-plate", 400, only="iron-ore"); hand(-5, -2, "W")
    for x, y, hx, hy, d in ((5, -1, 4, -1, "W"), (-7, -1, -5, 0, "E")): L.tl("gun-turret", x, y); hand(hx, hy, d, only=[PI, M])
    L.add(CHEM, 6, 2, recipe="ice-melting"); L.ins(4, 2, "W", only="ice")
    L.add(A2, -7, 2, recipe=P); hand(-5, 1, "E", P, 2000); L.ins(-5, 3, "W")
    L.pipe((5, 4), (-3, 4)); L.pipe((-3, 5), (-3, 5)); L.pipe((3, 5), (3, 5))
    L.add(CHEM, -2, 7, recipe="thruster-fuel"); L.add(LONG, -2, 5, "N", use_filters="true", filters=flt("carbon"))
    L.add(CHEM, 2, 7, recipe="thruster-oxidizer"); L.add(LONG, 2, 5, "N", use_filters="true", filters=flt("iron-ore"))
    L.add("thruster", 0, 14); L.pipe((-3, 9), (-3, 9)); L.pipe((-3, 12), (-3, 12)); L.tl("pump", -3, 10, "S", key="valve", **when("signal-S", 35)); wired.append("valve")
    L.pipe((3, 9), (3, 12)); L.pipe((2, 12), (2, 12))
    for x in (-9, -6, 6, 9): L.add("solar-panel", x, 6)
    for x in (-9, -6, 6, 9): L.add("solar-panel", x, 10)
    for x in (): L.add("solar-panel", x, 13)
    for x, y in ((-10, -5), (6, -7), (9, 0), (10, 3)): L.add("solar-panel", x, y)
    L.pole((-5, -5), (2, -5), (-1, -9), (5, -10), (9, -10), (-6, -10), (-10, -10), (-5, -1), (4, 0), (-5, 4), (-7, 8), (7, 8), (0, 5), (7, -5), (-4, 11), (4, 11), (8, 3), (-8, -5))
    for x, y in ((8, -8), (8, -6), (8, -4)): L.tl('accumulator', x, y)
    at = {k: (x, y) for k, n, x, y, *_ in L.ents}; at["valve"] = (-3, 10)
    print("wire joins:", " ".join("%d,%d" % at[k] for k in wired))
    L.write()
    # the guns come first, with the floor under them
    whole_ents = L.ents; at = {(x, y) for x, y in ((3, -5), (4, -1), (-5, 0), (4, -10), (6, -10), (8, -10), (10, -10))}; tur = {k for k, n, x, y, *_ in whole_ents if n == "gun-turret" and L.cells(n, x, y, "N")[0] and min(L.cells(n, x, y, "N")) in ((5, -1), (-7, -1), (4, -12), (6, -12), (8, -12), (10, -12))}
    L.ents = [e for e in whole_ents if e[0] in tur or (e[1] in (INS, "fast-inserter") and (e[2], e[3]) in at) or (e[1] in (BELT, "splitter", "underground-belt") and e[2] > 0) or e[1:4] == ("solar-panel", 6, -7) or (e[1] == POLE and (e[2], e[3]) in ((2, -5), (4, 0), (-5, -1), (-5, -5), (7, -5), (5, -10), (9, -10)))]
    first = {c for e in L.ents for c in L.cells(e[1], e[2], e[3], e[4])}
    print("guns:", [e[1:4] for e in L.ents]); L.wires = []; G2 = {k for k, *_ in L.ents}; gone = {k: v for k, v in lib.POLES.items() if k not in G2}; [lib.POLES.pop(k) for k in gone]; L.name = "wren_guns"; L.write(); lib.POLES.update(gone); L.name = "wren"; L.ents = whole_ents
    # in the quiet orbit of Nauvis she presses for a whole round trip
    lib.POLES.clear(); R = Lay("wren_rounds"); R.ins(-4, -5, "S", kind="fast-inserter", only="iron-plate", **when(M, 3200)); R.write()
    # and ice instead of carbon, once carbon enough is aboard: ice is water, water is fuel
    for nm, chunk, rec, sig, n in (("wren_drain", None, "carbonic-asteroid-crushing", "carbon", 3000), ("wren_ice", "oxide-asteroid-chunk", "oxide-asteroid-crushing", "ice", 300), ("wren_carbon", C, "carbonic-asteroid-crushing", "carbon", 700)):
        lib.POLES.clear(); I = Lay(nm); I.add("crusher", 1, -7, recipe=rec); I.add("asteroid-collector", 1, -11, **{"chunk-filter": json.dumps([chunk or "oxide-asteroid-chunk"])}); chunk = chunk or C      # drain: ice is caught already, the carbon in the bow is still crushed
        I.ins(0, -9, "N", only=chunk, **when(sig, n)); I.ins(1, -5, "S", only=chunk, **when(sig, n)); I.write()
    lib.POLES.clear(); lib.POLES.update(keep); json.dump(keep, open(lib.REG, "w"))
    pack = {(x, y) for x in range(-5, 5) for y in range(-5, 5)}; whole = set(L.used) | pack
    out, st = set(), [(-20, -20)]
    while st:
        c = st.pop()
        if c in out or c in whole or max(map(abs, c)) > 20: continue
        out.add(c); st += [(c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)]
    whole = {(x, y) for x in range(-20, 21) for y in range(-20, 21)} - out
    # nothing may stand behind the thruster
    need = sorted(whole - pack); print("wren: floor", len(need), "cells x", min(x for x, _ in whole), max(x for x, _ in whole), "y", min(y for _, y in whole), max(y for _, y in whole))
    # one piece: every cell reached from the hub
    seen, st = set(), [(0, 0)]
    while st:
        c = st.pop()
        if c in seen or c not in whole: continue
        seen.add(c); st += [(c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)]
    print("loose floor:", sorted(whole - seen)[:20])
    for y in range(-14, 18): print("%4d " % y + "".join("H" if (-4 <= x < 4 and -4 <= y < 4) else "#" if (x, y) in set(L.used) else "." if (x, y) in whole else " " for x in range(-14, 14)))
    for nm, cells in (("wren_floor", need), ("wren_floor1", sorted(first - pack))): open(os.path.join(HERE, "lua", nm + ".lua"), "w").write("-- the floor of Wren (written by make_s20.py): ARGS surface=platform-N\nlocal s, n = (ARGS.kv.name and (function() for _,p in pairs(game.forces.player.platforms) do if p.name==ARGS.kv.name then return p.surface end end end)() or game.surfaces[ARGS.kv.surface]), 0\nfor _, c in ipairs{" + ",".join("{%d,%d}" % c for c in cells) + "} do if s.get_tile(c[1], c[2]).name == 'empty-space' then s.create_entity{name='tile-ghost', inner_name='space-platform-foundation', position={c[1]+0.5, c[2]+0.5}, force='player'} n = n + 1 end end\nrcon.print(n .. ' floor ghosts')\n")
