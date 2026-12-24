"""led.py: the Ledger's builder. One world, stages of it, and the wires that gate and measure it.

  w = World()                         everything the base holds, by cell
  with w.stage("ring"):               what a paste holds
      p = w.pole(x, y, net="ring")    a pole; poles of one `net` share a red and a green wire, all share copper
      m = w.put("assembling-machine-1", x, y, recipe=..., on=("iron-plate", "<", 200), wire="red:ring")
  w.write()                           out/STAGE.fkp for every stage

A stage's file lists its own entities, and the older poles (and machines) its wires end on, so that a paste joins them.
`audit()` counts the machines with no gate: the brief of this run is that there are none."""
import json, os, sys, math, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path[:0] = [ROOT]
from fk.api import Catalog, read_terrain, read_layout
CAT = Catalog.load(); OUT = os.path.join(HERE, "out")
SIZE = {}
def size(n):
    if n not in SIZE: SIZE[n] = tuple(CAT.size(n))
    return SIZE[n]
D = {"N": 0, "E": 4, "S": 8, "W": 12}; V = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}; OPP = {"N": "S", "S": "N", "E": "W", "W": "E"}
VIRTUAL = ("signal-",)
def sig(n):
    if n.startswith("signal-"): return {"type": "virtual", "name": n}
    if n in ("signal-anything",): return {"type": "virtual", "name": n}
    if n in ("water", "crude-oil", "petroleum-gas", "light-oil", "heavy-oil", "steam", "sulfuric-acid", "lubricant"): return {"type": "fluid", "name": n}
    return {"type": "item", "name": n}
def cond(c):
    a, op, b = c
    return {"first_signal": sig(a), "comparator": op, **({"constant": b} if isinstance(b, int) else {"second_signal": sig(b)})}
REACH = {"small-electric-pole": 7.5, "medium-electric-pole": 9, "big-electric-pole": 32, "substation": 18}
SUPPLY = {"small-electric-pole": 2.5, "medium-electric-pole": 3.5, "big-electric-pole": 2, "substation": 9}
GATED = {"assembling-machine-1", "assembling-machine-2", "assembling-machine-3", "stone-furnace", "steel-furnace", "electric-furnace", "electric-mining-drill", "burner-mining-drill", "chemical-plant", "oil-refinery", "pumpjack", "pump", "crusher", "asteroid-collector", "rocket-silo"}

class E:
    def __init__(s, key, name, x, y, d, attrs, stage): s.key, s.name, s.x, s.y, s.d, s.attrs, s.stage = key, name, x, y, d, attrs, stage
    def wh(s):
        w, h = size(s.name); return (h, w) if s.d in ("E", "W") else (w, h)
    def box(s):
        if s.name.endswith("splitter") and s.d == "S": return s.x, s.y, s.x + 1, s.y       # a splitter's anchor turns with it
        if s.name.endswith("splitter") and s.d == "W": return s.x, s.y, s.x, s.y + 1
        if s.name in ("boiler", "heat-exchanger", "recycler") and s.d != "N":        # an even side turns about its anchor's cell
            w, h = size(s.name); c = [{"E": (-b, a), "S": (-a, -b), "W": (b, -a)}[s.d] for a in (-(w // 2), w - 1 - w // 2) for b in (-(h // 2), h - 1 - h // 2)]
            return s.x + min(a for a, _ in c), s.y + min(b for _, b in c), s.x + max(a for a, _ in c), s.y + max(b for _, b in c)
        w, h = s.wh(); return s.x - w // 2, s.y - h // 2, s.x - w // 2 + w - 1, s.y - h // 2 + h - 1
    def cells(s):
        x0, y0, x1, y1 = s.box(); return [(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)]
    def mid(s):
        x0, y0, x1, y1 = s.box(); return (x0 + x1 + 1) / 2, (y0 + y1 + 1) / 2

PCOAL = {(38, 48), (38, 52), (41, 45), (47, 42), (44, 50), (33, 48), (38, 46), (42, 44), (34, 52), (45, 50)}
def priority(p):
    """A pole of the coal station's own grid?"""
    return p.name in REACH and (98 <= p.x <= 140 and -36 <= p.y <= 1 or (p.x, p.y) in PCOAL or getattr(p, "net", "") == "power")
class World:
    def __init__(s, grounds=()):
        s.at, s.ents, s.wires, s.cur, s.n, s.stages, s.todo, s.nets = {}, {}, [], None, 0, [], [], {}
        s.hard = set(); s.res = {}
        for g in grounds:
            g = read_terrain(os.path.join(HERE, g)); s.hard |= set(g.blocking()) | {(x + a, y + b) for x, y in g.cliffs for a in (0, 1) for b in (0, 1)}
            for k, v in g.resources.items(): s.res.setdefault(k, {}).update(v)
    @contextlib.contextmanager
    def stage(s, name):
        old, s.cur = s.cur, name
        if name not in s.stages: s.stages.append(name)
        yield; s.cur = old
    def put(s, name, x, y, d="N", key=None, on=None, wire=None, cb=None, logi=None, **attrs):
        """`on`: the gate, (signal, op, constant). `wire`: "red:NET green:NET", the pole nets it hangs on. `logi`: a gate read from the robots' network with no wire."""
        s.n += 1; key = 'w/' + (key or f"{name.split('-')[0]}{s.n}"); a = dict(attrs)
        if on: a["circuit_enabled"] = True; a["circuit_condition"] = cond(on)
        if logi: a["connect_to_logistic_network"] = True; a["logistic_condition"] = cond(logi)
        if name.endswith('mining-drill') and on: a['circuit_read_resources'] = False        # else the ore under the drill counts as ore on the belt
        if cb: a.update(cb)
        e = E(key, name, x, y, d, a, s.cur)
        for c in e.cells():
            if c in s.at: raise SystemExit(f"{name} at {x},{y}: cell {c} holds {s.at[c].name} {s.at[c].key} of {s.at[c].stage}")
            if c in s.hard and name != "offshore-pump": raise SystemExit(f"{name} at {x},{y}: cell {c} is blocked ground")
        for c in e.cells(): s.at[c] = e
        s.ents[key] = e
        for w in (wire or "").split(): s.todo.append((e, *w.split(":")))
        return e
    def pole(s, x, y, net="main", name="medium-electric-pole"):
        if (x, y) in s.at and s.at[x, y].name == name and s.at[x, y].net == net: return s.at[x, y]
        e = s.put(name, x, y); e.net = net; s.nets.setdefault(net, []).append(e); return e
    def link(s, a, b, colour, ca="", cb=""): s.wires.append((colour, a.key + ("." + ca if ca else ""), b.key + ("." + cb if cb else ""), a, b))
    def hang(s, e, colour, net, c=""): s.todo.append((e, colour, net, c))
    def belt(s, pts, name="transport-belt", **kw):
        """A belt through the corner cells of pts; the last cell keeps the last direction."""
        out = []
        for i, ((x0, y0), (x1, y1)) in enumerate(zip(pts, pts[1:])):
            d = "E" if x1 > x0 else "W" if x1 < x0 else "S" if y1 > y0 else "N"; dx, dy = V[d]; n = abs(x1 - x0) + abs(y1 - y0)
            for k in range(n): out.append((x0 + dx * k, y0 + dy * k, d))
        out.append((*pts[-1], d)); return [s.put(name, x, y, d, **kw) for x, y, d in out]
    def ug(s, x, y, d, n, name="underground-belt"):
        dx, dy = V[d]; return s.put(name, x, y, d, ug="in"), s.put(name, x + dx * n, y + dy * n, d, ug="out")

    # -- wires -------------------------------------------------------------------------------------
    def _dist(s, a, b): (p, q), (u, v) = a.mid(), b.mid(); return math.hypot(p - u, q - v)
    def _tree(s, poles, same=None):
        """The shortest tree over poles, in the order they were placed (an older pole never waits on a newer)."""
        out, inn = [], poles[:1]
        for p in poles[1:]:
            pass
        left = list(poles[1:]); order = {st: i for i, st in enumerate(s.stages)}
        while left:
            best = None
            for p in left:
                for q in inn:
                    d = s._dist(p, q)
                    if d <= min(REACH[p.name], REACH[q.name]) + 0.001:
                        k = (max(order[p.stage], order[q.stage]), d)
                        if best is None or k < best[0]: best = (k, p, q)
            if best is None: return out, left
            _, p, q = best; out.append((p, q)); inn.append(p); left.remove(p)
        return out, left
    def finish(s):
        s.done = []
        poles = [p for v in s.nets.values() for p in v]
        tree, left = s._tree(poles)
        if left: print("  COPPER ISLAND:", [(p.x, p.y) for p in left][:10])
        have = {frozenset((a.key, b.key)) for a, b in tree}; s.done += [("copper", a.key, b.key, a, b) for a, b in tree]
        for i, a in enumerate(poles):            # loops: a lost pole must not cut the base in two
            for b in poles[i + 1:]:
                if s._dist(a, b) <= min(REACH[a.name], REACH[b.name], 9) - .01 and frozenset((a.key, b.key)) not in have:
                    if s._dist(a, b) <= 7.1: s.done.append(("copper", a.key, b.key, a, b))
        used, order, s.since = {}, {st: i for i, st in enumerate(s.stages)}, {}
        for e, colour, net, *_ in s.todo: used.setdefault(net, {}).setdefault(colour, order[e.stage]); used[net][colour] = min(used[net][colour], order[e.stage])
        for net, ps in s.nets.items():
            cs = used.get(net, ())
            if not cs: continue
            tree, left = s._tree(ps)
            if left: print(f"  SIGNAL ISLAND in {net}:", [(p.x, p.y) for p in left][:10])
            for c in cs:
                for a, b in tree: s.since[len(s.done)] = cs[c]; s.done.append((c, a.key, b.key, a, b))      # a wire comes with the first stage that uses its net
        order = {st: i for i, st in enumerate(s.stages)}
        for e, colour, net, *c in s.todo:
            c = c[0] if c else ""; ps = [p for p in s.nets.get(net, []) if order[p.stage] <= order[e.stage]]
            p = min(ps, key=lambda p: s._dist(p, e), default=None)
            if p is None or s._dist(p, e) > min(9, REACH[p.name]): print(f"  NO POLE of {net} for {e.name} {e.x},{e.y}", p and s._dist(p, e)); continue
            s.done.append((colour, p.key, e.key + ("." + c if c else ""), p, e))
        for colour, a, b, ea, eb in s.wires:
            if s._dist(ea, eb) > 9: print("  LONG WIRE", a, b, s._dist(ea, eb))
            s.done.append((colour, a, b, ea, eb))
        # power: every machine that draws
        for e in s.ents.values():
            if e.name in REACH or e.name in NOPOWER: continue
            x0, y0, x1, y1 = e.box()
            if not any(p.mid()[0] - SUPPLY[p.name] < x1 + 1 and p.mid()[0] + SUPPLY[p.name] > x0 and p.mid()[1] - SUPPLY[p.name] < y1 + 1 and p.mid()[1] + SUPPLY[p.name] > y0 and order[p.stage] <= order[e.stage] for p in poles): print(f"  DARK {e.name} {e.x},{e.y} ({e.stage})")
    def write(s, only=None):
        s.finish(); kept = [(i, d) for i, d in enumerate(s.done) if d[0] != "copper" or priority(d[3]) == priority(d[4])]; s.done = [d for _, d in kept]; s.since = {k: s.since[i] for k, (i, _) in enumerate(kept) if i in s.since}      # two grids (grid.py): no copper between them but the switch
        os.makedirs(OUT, exist_ok=True); order = {st: i for i, st in enumerate(s.stages)}
        for st in s.stages:
            if st.startswith("=") or only and st not in only: continue
            when = lambda i, w: max(order[w[3].stage], order[w[4].stage], s.since.get(i, 0))
            ws = [w for i, w in enumerate(s.done) if when(i, w) == order[st]]
            keys = {k for k, e in s.ents.items() if e.stage == st}; keys |= {e.key for w in ws for e in w[3:5]}
            ends = {e.key for w in ws for e in w[3:5]}
            got = set(map(id, ws)); ws += [w for i, w in enumerate(s.done) if id(w) not in got and w[3].key in keys and w[4].key in keys and when(i, w) <= order[st]]
            L = ["fkp 3 " + st, "cover power"] + [f"w {i} {c} {a} {b}" for i, (c, a, b, *_) in enumerate(ws)]
            for k in sorted(keys):
                e = s.ents[k]; at = " ".join(f"{p}={q(v)}" for p, v in e.attrs.items())
                L.append(f"e {k} {e.name} {e.x},{e.y}" + (f" {e.d}" if e.d != "N" or size(e.name) == (1, 1) and "belt" in e.name else "") + (" " + at if at else ""))
            f = os.path.join(OUT, st + ".fkp"); open(f, "w").write("\n".join(L) + "\n")
            if only is None or st in only:
                try: read_layout(f)
                except Exception as x: print("  BAD", st, str(x)[:300])
        s.audit()
    def load(s, stage, path, gates=None, skip=()):
        """A layout the toolkit's router made, as entities of this world. gates(entity) gives put's words for it."""
        l = read_layout(path); out = []; way = {0: "N", 4: "E", 8: "S", 12: "W", None: "N"}
        with s.stage(stage):
            for k, e in sorted(l.entities.items()):
                if e.name in skip: continue
                a = {p: v for p, v in dict(e.attrs).items() if p in ("ug", "recipe", "filter", "input_priority", "output_priority", "request_filters", "count")}
                if isinstance(a.get("recipe"), str): a["recipe"] = a["recipe"].split("@")[0]
                x, y = l.xy(e); kw = (gates(k, e) if gates else None) or {}; a.update(kw)
                out.append(s.put(e.name, x, y, way[l.dir(e)], key="L" + stage + k.replace("/", "_").replace("+", "").replace("=", ""), **a))
        return out
    def autopoles(s, stage, net, ents, name="medium-electric-pole", start=None, keep=()):
        """Poles on free ground until every machine of `ents` that draws is in reach of one, each joined to one before it. `start`: poles they may hang on (else this net's)."""
        need = [e for e in ents if e.name not in NOPOWER and e.name not in REACH or e.name in ("requester-chest",) and 0]; have = list(start or s.nets.get(net, [])); R, Sup = min(9, REACH[name]) if REACH[name] < 18 else 18, SUPPLY[name]; made = []
        def hit(x, y, e): x0, y0, x1, y1 = e.box(); return x + .5 - Sup < x1 + 1 and x + .5 + Sup > x0 and y + .5 - Sup < y1 + 1 and y + .5 + Sup > y0
        need = [e for e in need if not any(p.name == name and hit(p.x, p.y, e) for v in s.nets.values() for p in v)]
        with s.stage(stage):
            while need:
                best = None
                for p in have:
                    px, py = p.mid(); n = int(R)
                    for x in range(p.x - n, p.x + n + 1):
                        for y in range(p.y - n, p.y + n + 1):
                            if (x, y) in s.at or (x, y) in s.hard or (x, y) in keep or math.hypot(x + .5 - px, y + .5 - py) > min(R, REACH[p.name]): continue
                            c = sum(hit(x, y, e) for e in need); far = 0 if c else min(math.hypot(x + .5 - e.mid()[0], y + .5 - e.mid()[1]) for e in need)
                            k = (-c, far)
                            if best is None or k < best[0]: best = (k, x, y)
                if best is None: print("  NO ROOM for a pole"); break
                _, x, y = best; p = s.pole(x, y, net, name); have.append(p); made.append(p); need = [e for e in need if not hit(x, y, e)]
        return made
    def retune(s, name, ents):
        """The same machines with new settings: a file of their own, no wires (a paste over what stands changes the settings and leaves the wires)."""
        L = ["fkp 3 " + name]
        for e in ents: L.append(f"e {e.key} {e.name} {e.x},{e.y}" + (f" {e.d}" if e.d != "N" or "belt" in e.name else "") + " " + " ".join(f"{p}={q(v)}" for p, v in e.attrs.items()))
        open(os.path.join(OUT, name + ".fkp"), "w").write("\n".join(L) + "\n")
    def retune_as(s, name, ents, kind):
        """The same places with another kind of entity, as a file: an upgrade for later; the model keeps what it has."""
        old = [e.name for e in ents]
        for e in ents: e.name = kind
        s.retune(name, ents)
        for e, o in zip(ents, old): e.name = o
    def clear(s, x0, y0, x1, y1, keep=("medium-electric-pole",)):
        """Forget what stands in a box (poles stay) and give the plan's line that has robots take it."""
        gone = {s.at[x, y].key: s.at[x, y] for x in range(x0, x1 + 1) for y in range(y0, y1 + 1) if (x, y) in s.at and s.at[x, y].name not in keep}
        for k, e in gone.items():
            del s.ents[k]
            for c in e.cells(): s.at.pop(c, None)
        s.todo = [t for t in s.todo if t[0].key not in gone]; s.wires = [t for t in s.wires if t[3].key not in gone and t[4].key not in gone]
        return "\n".join("decon %d,%d,%d,%d" % e.box() for e in gone.values())          # one box a piece: a box over all would take the poles too
    def gates(s, net, item):
        return [e for e in s.ents.values() if any(t[0] is e and t[2] == net for t in s.todo) and e.attrs.get("circuit_condition", {}).get("first_signal", {}).get("name") == item]
    def audit(s):
        bad = [e for e in s.ents.values() if e.name in GATED and not e.attrs.get("circuit_enabled") and not e.attrs.get("connect_to_logistic_network")]
        n = sum(e.name in GATED for e in s.ents.values()); print(f"audit: {n - len(bad)} of {n} machines gated" + (f"; NOT: {[(e.name, e.x, e.y) for e in bad][:8]}" if bad else ""))
    def bill(s, st):
        c = {}
        for e in s.ents.values():
            if e.stage == st: c[e.name] = c.get(e.name, 0) + 1
        return dict(sorted(c.items(), key=lambda t: -t[1]))
def q(v):
    if v is True: return "true"
    if v is False: return "false"
    if isinstance(v, (dict, list)): return "'" + json.dumps(v, separators=(",", ":"), sort_keys=True) + "'"
    return str(v)
NOPOWER = {"transport-belt", "fast-transport-belt", "underground-belt", "splitter", "fast-underground-belt", "fast-splitter", "pipe", "pipe-to-ground", "stone-furnace", "steel-furnace", "burner-mining-drill", "burner-inserter", "requester-chest", "storage-chest", "passive-provider-chest", "iron-chest", "active-provider-chest", "buffer-chest", "offshore-pump", "heat-pipe", "heat-exchanger", "nuclear-reactor", "steam-turbine", "boiler", "steam-engine", "gun-turret", "constant-combinator", "storage-tank", "stone-wall", "solar-panel", "accumulator", "steel-chest", "display-panel"}
def request(**items): return {"sections": [{"index": 1, "filters": [{"index": i + 1, "name": k.replace("_", "-"), "quality": "normal", "comparator": "=", "count": v} for i, (k, v) in enumerate(items.items())]}]}
