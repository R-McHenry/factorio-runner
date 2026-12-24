"""Grow the noodle. One design (noodle.fk) only ever gets longer; every compile starts from the layout of the last one,
so what stands stays, and each new net finds its own way through it. No plan, no grid: a piece goes where there is room.
  python grow.py STEP [--free x0,y0,x1,y1] writes out/STEP.fkp (the whole noodle) and noodle.fkp (the state)."""
import os, sys, time, json, dataclasses
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE), HERE]
from fk.api import *
from scripts.bill import bill_of
from write import write
os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
CAT = Catalog.load()
P = lambda f: os.path.join(HERE, f)
def rect(x0, y0, x1, y1): return {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}
def cells(l): return {tuple(c) for e in l.entities.values() for c in l.cells(CAT, e)}
KIT = rect(6, 6, 9, 9) | rect(7, 14, 17, 20) | rect(20, 14, 21, 19) | rect(2, 8, 4, 9) | {(8, 11)} | rect(5, -11, 17, -8) | {(21,13),(21,17)}
KITPOLES = [(8, 11), (10, 14), (14, 14), (10, 18), (14, 18), (21, 13), (21, 17)]

def split(lay, name, pick):
    """out/NAME.fkp: the part of a layout whose keys start with one of `pick`."""
    ks = {k for k in lay.entities if any(k == p or k.startswith(p + "/") for p in pick)}
    s = lay.with_entities(remove=[k for k in lay.entities if k not in ks])
    s = dataclasses.replace(s, wires=tuple(w for w in lay.wires if w.a in ks and w.b in ks))
    print("  ", name, write_layout(s, P(f"out/{name}.fkp")).entities)
def without(lay, name, pick):
    ks = {k for k in lay.entities if any(k == p or k.startswith(p + "/") for p in pick)}
    s = lay.with_entities(remove=ks); s = dataclasses.replace(s, wires=tuple(w for w in lay.wires if w.a not in ks and w.b not in ks))
    print("  ", name, write_layout(s, P(f"out/{name}.fkp")).entities)

def grow_by(d, lay, t, skip, groups, off, eff, surface, work, state):
    """One strand after another. What comes out whole is kept in the state, so the next try only lays what failed."""
    todo = [n for n in d.nets if n not in skip and "/" not in n]; done = set(d.nets) - set(todo); r = None
    order = [tuple(x for x in g if x in todo) for g in groups]; order = [g for g in order if g]
    order += [(n,) for n in todo if not any(n in g for g in order)]
    again = []
    for g in order:
        s = time.time()
        opt = Options(share=Scoped(len(g) > 1), skip=tuple(skip) + tuple(n for o in order if o != g for n in o), keep_off=off, work=work, effort=Scoped(eff, nets=tuple((n, dataclasses.replace(eff, ground=False)) for n in surface)))
        r1 = route(d, lay, t, options=opt); whole = [f for n in g for f in judge(d, r1.layout, t, only=n).findings if not f.warning]      # the whole is judged once, at the end
        known = {n for o in order if o != g for n in o}; whole = [f for f in whole if f.where not in known and not any(f"net {n} " in f.msg for n in known)]; mine = whole
        others = []
        ok = not mine and not others
        print(f"    {'+'.join(g)}: {'laid' if ok else 'NOT LAID'} {time.time()-s:.0f}s", "" if ok else " | ".join(f"{f.code} {f.where} {f.msg[:260]}" for f in (mine or others)[:2]), flush=True)
        if ok:
            try: write_layout(r1.layout, P(state + ".try")); lay = r1.layout; r = r1
            except Exception as x: ok = False; print("      but two pieces on one cell:", str(x)[:300])
        if not ok and g not in again: again.append(g); order.append(g)      # once more at the end, when the others lie
        if not ok and r is None: r = dataclasses.replace(r1, layout=lay)
    if r is None: r = route(d, lay, t, options=Options(skip=tuple(skip), keep_off=off))
    return dataclasses.replace(r, layout=lay)

def gone(step, start, benches=()):
    """out/STEP.decon: plan lines that order out what the last day's layout held and this one does not (a strand laid anew leaves its old hands behind, and an old hand puts the wrong thing in the right chest)."""
    a, b = read_layout(P(f"out/{start}.fkp")), read_layout(P(f"out/{step}.fkp"))
    new = {(e.name, tuple(b.xy(e))) for e in b.entities.values()}; keep = cells(b)
    dead = [e for k, e in a.entities.items() if (e.name, tuple(a.xy(e))) not in new and not any(k.startswith(x) for x in benches)]
    net = {(e.name, tuple(b.xy(e))): dict(e.attrs).get("net") for e in b.entities.values()}      # a belt or pipe that changes its net goes too: it would keep the old net's items and stop the new one
    dead += [e for k, e in a.entities.items() if ("belt" in e.name or "pipe" in e.name) and (e.name, tuple(a.xy(e))) in net and net[(e.name, tuple(a.xy(e)))] != dict(e.attrs).get("net") and not any(k.startswith(x) for x in benches)]
    c = {tuple(q) for e in dead for q in a.cells(CAT, e)}; out = []
    while c:
        x0, y0 = min(c, key=lambda p: (p[1], p[0])); x1, y1 = x0, y0
        while (x1 + 1, y0) in c: x1 += 1
        while all((x, y1 + 1) in c for x in range(x0, x1 + 1)): y1 += 1
        out.append(f"  decon {x0},{y0},{x1},{y1}"); c -= rect(x0, y0, x1, y1)
    open(P(f"out/{step}.decon"), "w").write("\n".join(out)); print("  out:", len(dead), "pieces in", len(out), "boxes")

def bill_new(step, start):
    """What the day takes beyond what stands: ITEM -> count."""
    a, b = ({l.item: l.count for l in bill_of(read_layout(P(f"out/{n}.fkp"))).lines} for n in (start, step))
    return {k: v - a.get(k, 0) for k, v in b.items() if v > a.get(k, 0)}

def main(step, day, groups=(), research="none", tier="transport-belt", hands=("inserter", "long-handed-inserter"), pole="medium-electric-pole", fresh=False, src="noodle.fk", state="noodle.fkp", stands="kit.json", extra=(), work=None, relay=(), repole=None, surface=("water",), start=None):
    t0 = time.time()
    if start: import shutil; shutil.copy(P(state + ".try") if "--keep" in sys.argv else P(f"out/{start}.fkp"), P(state))      # --keep: go on from what the last try laid
    force(research=research); write(day)
    d = elaborate(P(src)); g = read_terrain(P("ground12.txt" if day >= 11 else "ground.txt"))
    for f in d.findings:
        if not f.warning: print("  design:", f.code, f.where, f.msg[:200])
    stand = read_reading(P(stands))
    prior = None if fresh or not os.path.exists(P(state)) else P(state)
    base = standing_layout(d, prior) if prior else standing_layout(d)
    if relay: base = base.with_entities(remove=[k for k, e in base.entities.items() if dict(e.attrs).get("net") in relay])      # strands taken up to be laid again
    mine = cells(base)
    # poles are no part of the design, so standing_layout leaves them out: they are carried by hand, or every day would move them all
    old = read_layout(P(f'out/{start}.fkp') if start else prior) if prior else None
    pk = {k: e for k, e in old.entities.items() if k.startswith("+") and "electric-pole" in e.name} if old else {}
    if repole: pk = {k: e for k, e in pk.items() if not (repole[0] <= old.xy(e)[0] <= repole[2] and repole[1] <= old.xy(e)[1] <= repole[3])}      # small poles in this box are set anew: they stand in a strand's way
    polecells = {tuple(c) for k in pk for c in old.cells(CAT, pk[k])}; clash = {k for k in pk if tuple(old.xy(pk[k])) in mine}
    if clash: print("  STANDS ON A POLE:", [tuple(old.xy(pk[k])) for k in clash])
    hard = set(g.blocking()) | g.cliffs | (KIT - rect(5, -11, 17, -8) if day >= 5 else KIT) | set(extra)      # from day 6 on the wells are ours
    bad = mine & hard
    if bad: print("  ON HARD GROUND", sorted(bad)[:10])
    seen = {}
    for k, e in base.entities.items():
        for c in base.cells(CAT, e):
            if tuple(c) in seen: print("  OVERLAP", tuple(c), k, seen[tuple(c)])
            seen[tuple(c)] = k
    ports = [base.xy(e) for e in base.entities.values() if e.name == "roboport"] + [(8, 8)]
    far = rect(-200, -140, 340, 180) if day >= 9 else set()      # no robot builds beyond 55 cells of a port: ten belts there stood as ghosts for good
    for px, py in ports: far -= rect(px - 55, py - 55, px + 54, py + 54)
    off = frozenset((hard | polecells | far) - mine)
    t = asks(d)
    eff = Effort(lanes=True, ground=True, inserters=hands, tier=tier)
    skip = [] if not prior else [n for n, how, _ in plan_routes(d, base, t).nets if how in ("keep", "carried")]
    print("  to route:", [n for n in d.nets if n not in skip and "/" not in n])
    r = grow_by(d, base, t, skip, groups, off, eff, surface, work, state)
    t1 = time.time()
    j = judge(d, r.layout, t, routed=r); t2 = time.time()
    say = [f for f in j.findings if not f.warning]
    w = place_wires(d, r.layout, keep_off=off); say += [f for f in w.findings if not f.warning]
    lay, poles, ports = join_standing(w.layout, stand)
    if pk:
        node = next(iter(lay.entities.values())).piece.node; lay = lay.with_entities([dataclasses.replace(e, piece=type(e.piece)(*old.xy(e), None, node)) for e in pk.values()]); have = {(x.a, x.b, x.colour) for x in lay.wires}
        lay = dataclasses.replace(lay, covers=tuple(dict.fromkeys(tuple(lay.covers) + tuple(old.covers))))
        lay = dataclasses.replace(lay, wires=tuple(lay.wires) + tuple(x for x in old.wires if x.colour == "copper" and x.a in lay.entities and x.b in lay.entities and (x.a, x.b, x.colour) not in have and (x.a in pk or x.b in pk)))
    own = [k for k, e in w.layout.entities.items() if "electric-pole" in e.name] + list(pk)
    c = place_poles(lay, name="d" + step, pole=pole, standing=list(poles) + own, keep_off=off); say += [f for f in c.findings if not f.warning]
    lay = merge(lay, c.layout)
    ore = {o: set(m) for o, m in g.resources.items()}
    for k, e in lay.entities.items():
        if "mining-drill" in e.name:
            it = dict(e.attrs).get("item") or dict(e.attrs).get("resource"); n = {o: len(set(map(tuple, lay.cells(CAT, e))) & m) for o, m in ore.items()}
            if not any(n.values()): print("  DRILL ON NOTHING", k)
    from better import BETTER
    up = [dataclasses.replace(e, name=BETTER[k.split("/")[0]][1]) for k, e in lay.entities.items() if k.split("/")[0] in BETTER and BETTER[k.split("/")[0]][0] <= day and e.name == "assembling-machine-1"]
    if up: lay = lay.with_entities(up)
    write_layout(lay, P(state)); n = write_layout(lay, P(f"out/{step}.fkp")).entities
    print(f"{step}: {n} pieces, route {t1-t0:.0f}s judge {t2-t1:.0f}s all {time.time()-t0:.0f}s verdict {j.verdict.complete if hasattr(j.verdict,'complete') else j.verdict}")
    print("  ", ", ".join(f"{l.item} {l.count:g}" for l in bill_of(lay).lines))
    if start: gone(step, start); print("   new:", ", ".join(f"{k} {v:g}" for k, v in bill_new(step, start).items()))
    dead = {f.where for f in say if f.code == "unrouted"}
    say = [f for f in say if not (f.code in ("short", "no-route") and (f.where in dead or any(f"net {n} " in f.msg for n in dead)))]
    for f in say[:18]: print("  ", f.code, f.where, f.msg[:230])
    return d, lay, j
if __name__ == "__main__":
    import argparse
    a = argparse.ArgumentParser(); a.add_argument("step"); a.add_argument("--research", default="none"); a.add_argument("--fresh", action="store_true"); a.add_argument("--tier", default="transport-belt")
    v = a.parse_args(); main(v.step, research=v.research, fresh=v.fresh, tier=v.tier)
