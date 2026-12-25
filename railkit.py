"""railkit: reusable railway modules, drawn by a turtle on rail geometry measured in the game (lab/railtable.json).

Right-hand traffic, two lanes 4 apart. A heading is 16-way (0 north, 4 east, 8 south, 12 west).
A turtle stands on a rail END; every module takes a turtle and leaves it where the lane goes on.

  lane(t, n)            n tiles of track, with a block signal every BLOCK tiles
  layby(t, k)           k parallel stopping tracks beside a lane (stations, depots, fuel stops)
  loop(o)               turns a double line's outgoing lane back into its incoming one
  tee(...)              three-way junction of double lines
"""
from __future__ import annotations
import json, os, zlib, base64
from dataclasses import dataclass
HERE = os.path.dirname(os.path.abspath(__file__))
_T = {r["dir"]: r for r in json.load(open(os.path.join(HERE, "lab", "railtable.json")))}
CARS = 3                 # one locomotive, two wagons
TRAIN = CARS * 7         # tiles a standing train takes
BLOCK = 32

class Sheet:
    """Entities by (name, x, y, dir) in game positions, so a piece laid twice stands once."""
    def __init__(s): s.e = {}; s.wires = []; s.trains = []
    def put(s, name, x, y, d=0, **kw):
        k = (name, x, y, d % 16)
        if name == "rail-signal" and ("rail-chain-signal", x, y, d % 16) in s.e: return k      # where two modules meet the chain signal stays
        if name == "rail-chain-signal": s.e.pop(("rail-signal", x, y, d % 16), None)
        s.e.setdefault(k, {}).update(kw); return k
    def merge(s, o):
        for k, v in o.e.items(): s.e.setdefault(k, {}).update(v)
        s.wires += o.wires; s.trains += o.trains; return s
    def bill(s):
        b = {}
        for (n, *_), _v in s.e.items():
            i, c = {"straight-rail": ("rail", 1), "curved-rail-a": ("rail", 3), "curved-rail-b": ("rail", 3), "half-diagonal-rail": ("rail", 2)}.get(n, (n, 1))
            b[i] = b.get(i, 0) + c
        return b
    def blueprint(s):
        ids = {k: i + 1 for i, k in enumerate(sorted(s.e))}
        ents = [dict(entity_number=ids[k], name=k[0], position={"x": k[1], "y": k[2]}, **({"direction": k[3]} if k[3] else {}), **s.e[k]) for k in sorted(s.e)]
        bp = {"item": "blueprint", "entities": ents, "version": 562949954076673}
        if s.wires: bp["wires"] = [[ids[a], ca, ids[b], cb] for a, ca, b, cb in s.wires]
        sch = [dict(locomotives=[ids[l] for l in locos], schedule=sc) for locos, sc in s.trains]
        if sch: bp["schedules"] = sch
        return bp
    def string(s): return "0" + base64.b64encode(zlib.compress(json.dumps({"blueprint": s.blueprint()}).encode(), 9)).decode()

@dataclass
class Turtle:
    s: Sheet; x: float; y: float; h: int
    def copy(t): return Turtle(t.s, t.x, t.y, t.h)
    def step(t, dh=0):
        """One piece: straight on, or a sixteenth to the left (-1) or right (+1)."""
        g = (t.h + dh) % 16
        opts = [e for e in _T[t.h]["ext"] if e["gd"] == g and "ramp" not in e["name"]]
        e = opts[0]
        t.s.put(e["name"], t.x + e["dx"], t.y + e["dy"], e["d"])
        t.x += e["gx"]; t.y += e["gy"]; t.h = g; return t
    def fwd(t, tiles):
        assert t.h % 4 == 0 and tiles % 2 == 0, (t.h, tiles)
        for _ in range(tiles // 2): t.step()
        return t
    def right(t, n=1):
        for _ in range(n): t.step(1)
        return t
    def left(t, n=1):
        for _ in range(n): t.step(-1)
        return t
    def signal(t, chain=False):
        """A signal for trains running this way, at this rail end, on their right."""
        o = _T[t.h]["out"]
        t.s.put("rail-chain-signal" if chain else "rail-signal", t.x + o[0], t.y + o[1], o[2]); return t
    def stop(t, name, **kw):
        """A stop whose train's nose stands at this rail end."""
        dx, dy = {0: (2, 1), 4: (-1, 2), 8: (-2, -1), 12: (1, -2)}[t.h]
        return t.s.put("train-stop", t.x + dx, t.y + dy, t.h, station=name, **kw)

def unit(h): return {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}[h % 16]

def lane(t, n, signals=True, block=BLOCK):
    done = 0
    while done < n:
        m = min(block, n - done); t.fwd(m); done += m
        if signals and m == block: t.signal()
    return t

def shift(t, side, rows):
    """Moves over by 4 * rows tiles sideways: a sixteenth out, half diagonals, a sixteenth back. 6 + 8 * rows tiles long."""
    t.step(side)
    for _ in range(2 * rows - 1): t.step()
    t.step(-side); return t

LAYBY = 2 * 14 + 2 * 4 + TRAIN + 1       # tiles along the lane that a layby of one track takes
def layby(t, k=1, side=1, length=TRAIN + 1, names=(), stop_kw=None):
    """k stopping tracks beside the lane, the i-th 4*(i+1) tiles off it. Returns the noses' positions [(x, y, h), ...]
    and leaves the turtle on the lane past the merge. Total length along the lane: 14+8*(k-1), length+8, the same again."""
    s = t.s; noses = []
    ramp = 6 + 8 * k; plat = length + 8 - (length % 2)
    t.signal(chain=True)
    main = t.copy()
    for i in range(k):
        b = t.copy(); shift(b, side, i + 1)
        off = ramp - (6 + 8 * (i + 1))
        b.fwd(off + 2); b.signal(); b.fwd(plat - 4)
        noses.append((b.x, b.y, b.h))
        if i < len(names) and names[i]: b.stop(names[i], **(stop_kw or ({"manual_trains_limit": 1} if names[i] == DEPOT else {})))        # without a limit idle trains queue on the lane and shut loaded ones in
        b.fwd(2); b.signal(chain=True); b.fwd(off); shift(b, -side, i + 1)
    main.fwd(ramp + 2); main.signal(); main.fwd(plat - 4); main.signal(chain=True); main.fwd(ramp + 2); main.signal()
    t.x, t.y = main.x, main.y
    return noses

def back(t, other):
    """Lays straight track from t until it meets the point other."""
    dx, dy = unit(t.h); n = (other[0] - t.x) * dx + (other[1] - t.y) * dy
    assert n >= 0 and abs((other[0] - t.x) * dy) + abs((other[1] - t.y) * dx) < .01, (t, other)
    return t.fwd(int(n))

def loop(out, n_after=0):
    """Turns the outgoing lane round to the left and brings it back 4 tiles to its left. Returns the turtle on the incoming lane."""
    t = out.copy(); shift(t, 1, 3); t.left(4); t.fwd(2); t.left(4); shift(t, -1, 3)
    return t

def tee(s, x, y, h=4, short_exit=False):
    """Junction on a main line running along h whose outgoing lane enters at (x, y); the branch leaves to the right.
    Returns dict of turtles: 'on' (main outgoing leaves), 'back' (main incoming leaves, at the near end),
    'branch' (branch outgoing leaves) and points where the other lanes must arrive: 'in_far', 'in_branch' (x, y, h)."""
    f, r = unit(h), unit(h + 4)
    P = lambda a, b: (x + f[0] * a + r[0] * b, y + f[1] * a + r[1] * b)
    def T(a, b, hh): return Turtle(s, *P(a, b), (h + hh) % 16)
    on = T(0, 0, 0).signal(chain=True); on.fwd(30); on.signal(chain=short_exit)
    west = T(30, -4, 8).signal(chain=True); west.fwd(30); west.signal()          # short_exit: less than a train fits behind this tee, so nobody may stop there: he would stand in the junction
    b = T(0, 0, 0); b.right(4); b.signal()
    T(26, -4, 8).left(4).fwd(4)
    n = T(17, 13, -4).signal(chain=True); n.copy().right(4)
    n.copy().fwd(4).left(4)
    return dict(on=on, back=west, branch=b, in_far=(*P(30, -4), (h + 8) % 16), in_branch=(*P(17, 13), (h - 4) % 16))

# ---- stations: everything stands on the outer (right-hand) side of an outermost stopping track
LOAD, DEPOT, FUEL = "Load", "Depot", "Fuel"
FLUIDS = {"crude-oil", "water", "light-oil", "heavy-oil", "petroleum-gas", "sulfuric-acid", "lubricant"}
LOAD_F = "Load fluid"
def load_name(item): return LOAD_F if item in FLUIDS else LOAD
def drop_name(item): return f"Drop [{'fluid' if item in FLUIDS else 'item'}={item}]"
STACK = {"iron-ore": 50, "copper-ore": 50, "coal": 50, "stone": 50, "iron-plate": 100, "copper-plate": 100, "steel-plate": 100}
def trainload(item): return 50000 * (CARS - 1) if item in FLUIDS else 2000 * (CARS - 1)       # one size for ore and plate since 58:13: at 8000 for plates, 7437 steel lay an hour under the threshold

class Frame:
    """Local places beside a nose: a tiles back from the nose, b tiles to the right of the track's middle (tile centres)."""
    def __init__(s, sheet, nose): s.s = sheet; s.x, s.y, s.h = nose; s.f = unit(s.h); s.r = unit(s.h + 4)
    def at(s, a, b): return s.x - s.f[0] * a + s.r[0] * b, s.y - s.f[1] * a + s.r[1] * b
    def put(s, name, a, b, d=0, **kw): return s.s.put(name, *s.at(a, b), (s.h + d) % 16, **kw)

RED, GREEN, OUT_RED, OUT_GREEN, COPPER = 1, 2, 3, 4, 5
def sig(n): return {"type": "virtual", "name": n} if n.startswith("signal-") else {"type": "fluid" if n in FLUIDS else "item", "name": n}
def arith(a, op, b, out, a_nets=None, b_nets=None):
    c = {"operation": op, "output_signal": sig(out)}
    c["first_signal" if isinstance(a, str) else "first_constant"] = sig(a) if isinstance(a, str) else a
    c["second_signal" if isinstance(b, str) else "second_constant"] = sig(b) if isinstance(b, str) else b
    if a_nets: c["first_signal_networks"] = {"red": "r" in a_nets, "green": "g" in a_nets}
    if b_nets: c["second_signal_networks"] = {"red": "r" in b_nets, "green": "g" in b_nets}
    return {"control_behavior": {"arithmetic_conditions": c}}
def decide(sign, take):
    """L on red compared with L on green; passes on the L of one wire."""
    L = sig("signal-L"); one = lambda r: {"red": r, "green": not r}
    return {"control_behavior": {"decider_conditions": {"conditions": [{"first_signal": L, "second_signal": L, "comparator": sign, "first_signal_networks": one(True), "second_signal_networks": one(False)}],
            "outputs": [{"signal": L, "copy_count_from_input": True, "networks": one(take == "r")}]}}}
def const(**items):
    return {"control_behavior": {"sections": {"sections": [{"index": 1, "filters": [{"index": i + 1, "type": sig(k)["type"], "name": k, "quality": "normal", "comparator": "=", "count": n} for i, (k, n) in enumerate(items.items())]}]}}}

PUMP_AT = 9.5            # a wagon's pump: measured on the bench
def station(s, nose, item, kind, hand="fast-inserter", belt_hand="inserter", chest="steel-chest", belt="transport-belt", belt_dir=0, pole="medium-electric-pole", keep=1, limit=None, radar=True, unload=True, cab_left=False, cab_a=(5.5, 4.5), pole_b=2.5):
    """kind 'load': belt -> hands -> chests -> hands -> wagons, open when a full train waits here AND somebody wants one.
    kind 'drop': the way back, and tells the radars how many trains it can still take.
    belt_dir 0: the belt runs the way the train faces; 8: against it. Rows: 1.5 hand, 2.5 chest, 3.5 hand, 4.5 belt.
    Returns the belt's two ends (first, last) as game positions."""
    F = Frame(s, nose); TL = trainload(item)
    chests = []; fluid = item in FLUIDS
    if fluid:
        # pumps at the wagons, a row of pipes, six tanks of 25,000 on it; the pipe's far end is what the caller connects to
        for w in range(CARS - 1): F.put("pump", PUMP_AT + 7 * w, 2, 12 if kind == "load" else 4)
        for a in range(18): F.put("pipe", 7.5 + a, 3.5)
        for i in range(6): chests.append(F.put("storage-tank", 8.5 + 3 * i, 5.5))
    for w in range(0 if fluid else CARS - 1):
        for c in range(6):
            a = 7.5 + 7 * w + c
            # the direction names where the hand picks: load picks from the right (4), drop from the left (12)
            F.put(hand, a, 1.5, 4 if kind == "load" else 12); F.put(belt_hand, a, 3.5, 4 if kind == "load" else 12)
            if not unload: s.e.pop((belt_hand,) + F.at(a, 3.5) + ((F.h + (4 if kind == "load" else 12)) % 16,), None)       # provider chests: the robots empty them
            chests.append(F.put(chest, a, 2.5, **({"bar": 12} if kind == "load" else {})))        # a bar, or the first chests on the belt hoard and the last wagon waits
    s_chests = []
    for k in chests:                                              # chests have no direction
        v = s.e.pop(k); s_chests.append(s.put(k[0], k[1], k[2], 0, **v))
    poles = [F.put(pole, 6.5 + 7 * i, 2.5 if i else pole_b) for i in range(CARS)]
    poles = [s.put(p[0], p[1], p[2], 0, **s.e.pop(p)) for p in poles]
    for a, b in zip(poles, poles[1:]): s.wires.append((a, COPPER, b, COPPER))
    ends = []
    if fluid: ends = [F.at(24.5, 3.5)]
    elif not unload: ends = [F.at(7.5, 2.5)]
    elif kind == "drop" and CARS == 3:
        # hands fill only the far lane, so each wagon has its own belt and the two meet head on from both sides: a full belt of two lanes
        for a in range(6): F.put(belt, 7.5 + a, 4.5, 8); F.put(belt, 14.5 + a, 4.5, 8)
        F.put(belt, 13.5, 4.5, 4)
        for a in range(7): F.put(belt, 13.5 + a, 5.5, 8)
        F.put(belt, 20.5, 5.5, 4); F.put(belt, 20.5, 6.5, 8); F.put(belt, 21.5, 6.5, 12)
        F.put(belt, 20.5, 4.5, 8); F.put(belt, 21.5, 4.5, 4); F.put(belt, 21.5, 5.5, 8)
        ends = [F.at(7.5, 4.5), F.at(21.5, 5.5)]
    else:
        cells = [7.5 + i for i in range(7 * (CARS - 1) - 1)]
        for a in (reversed(cells) if belt_dir == 0 else cells): F.put(belt, a, 4.5, belt_dir); ends.append(F.at(a, 4.5))
    W = s.wires
    for a, b in zip(s_chests, s_chests[1:]): W.append((a, GREEN, b, GREEN))
    # the cabinet beside the locomotive: combinators in a row at 4..5 to the right, the radar behind them
    st = Turtle(s, *nose).stop(load_name(item) if kind == "load" else drop_name(item), control_behavior={"set_trains_limit": True, "trains_limit_signal": sig("signal-L"), "read_trains_count": True, "trains_count_signal": sig("signal-T")}, manual_trains_limit=1)
    # cab_left: on the other side of the track, where a bay has a neighbour on its right; two rows are enough for a Drop's three
    def comb(i, name, **kw): return F.put(name, (4.5, 1.5, 2.5)[i], -2, 12, **kw) if cab_left else F.put(name, .5 + i, 5, 4, **kw)      # input on the track's side
    cab = F.put(pole, *((3.5, -1.5) if cab_left else (cab_a[0], 3.5))); cab = s.put(cab[0], cab[1], cab[2], 0, **s.e.pop(cab)); W.append((cab, COPPER, poles[0], COPPER))
    if not cab_left and radar: cab2 = F.put(pole, 3.5, 7.5); cab2 = s.put(cab2[0], cab2[1], cab2[2], 0, **s.e.pop(cab2)); W.append((cab2, COPPER, cab, COPPER))   # one pole alone misses the radar
    A, D = "arithmetic-combinator", "decider-combinator"
    count = comb(0, A, **arith("signal-T", "*", -1, item))              # trains bound for here are no longer wanted elsewhere
    W.append((st, GREEN, count, GREEN))
    if kind == "drop":
        K = int(keep * TL)
        k = F.put("constant-combinator", *((5.5, -1.5) if cab_left else (cab_a[1], 3.5)), 0, **const(**{item: -K})); W.append((s_chests[0], GREEN, k, GREEN))
        want = comb(1, A, **arith(item, "/", -TL, item)); lim = comb(2, A, **arith(item, "/", -TL, "signal-L"))
        W += [(k, GREEN, lim, GREEN), (lim, GREEN, want, GREEN), (want, OUT_RED, count, OUT_RED), (lim, OUT_GREEN, st, GREEN)]
    else:
        have = comb(4, A, **arith(item, "/", TL, "signal-L"))
        wish = comb(1, A, **arith(item, "+", "signal-T", "signal-L", "r", "g"))
        d1 = comb(2, D, **decide("<", "r")); d2 = comb(3, D, **decide("≥", "g"))
        W += [(s_chests[0], GREEN, have, GREEN), (count, GREEN, wish, GREEN), (count, OUT_RED, wish, RED),
              (wish, OUT_RED, d1, RED), (d1, RED, d2, RED), (have, OUT_GREEN, d2, GREEN), (d2, GREEN, d1, GREEN), (d1, OUT_GREEN, d2, OUT_GREEN), (d1, OUT_GREEN, st, GREEN)]
    if radar:
        r = F.put("radar", 1.5, 8.5); r = s.put("radar", r[1], r[2], 0, **s.e.pop(r)); W.append((r, RED, count, OUT_RED))
    return ends[0], ends[-1]

def fuel_stop(s, nose, hand="fast-inserter", belt="transport-belt", pole="medium-electric-pole"):
    """A stop with hands that put coal off a belt at 2.5 to the right into the locomotive. The belt comes from behind (a = 8) and ends at a = 3."""
    F = Frame(s, nose); Turtle(s, *nose).stop(FUEL, manual_trains_limit=1)
    F.put(hand, 4.5, 1.5, 4); F.put(hand, 3.5, 1.5, 4)
    for a in range(5): F.put(belt, 7.5 - a, 2.5, 0)
    p = F.put(pole, 5.5, 1.5); return s.put(p[0], p[1], p[2], 0, **s.e.pop(p)), F.at(7.5, 2.5)

# ---- the one schedule every cargo train has
PARAM, PARAM_F = "signal-item-parameter", "signal-fluid-parameter"
def cargo_schedule(group="Cargo"):
    """Cargo and Tank trains keep the same timetable; only the wildcard and the name of the pickup differ."""
    LOAD, PARAM = (LOAD_F, PARAM_F) if group == "Tank" else (globals()["LOAD"], globals()["PARAM"])
    return {"group": group, "records": [
        {"station": LOAD, "wait_conditions": [{"compare_type": "or", "type": "full"}, {"compare_type": "or", "type": "inactivity", "ticks": 3600}]},
        {"station": DEPOT, "wait_conditions": [{"compare_type": "or", "type": "inactivity", "ticks": 120}]}],
        "interrupts": [{"name": "Deliver fluid" if group == "Tank" else "Deliver", "conditions": [{"compare_type": "or", "type": "fluid_count" if group == "Tank" else "item_count", "condition": {"first_signal": sig(PARAM), "comparator": ">", "constant": 0}}],
                        "targets": [{"station": f"Drop [virtual-signal={PARAM}]", "wait_conditions": [{"compare_type": "or", "type": "empty"}]}], "inside_interrupt": False},
                       {"name": "Refuel", "conditions": [{"compare_type": "or", "type": "fuel_item_count_any", "condition": {"first_signal": sig("coal"), "comparator": "<", "constant": 25}}],
                        "targets": [{"station": FUEL, "wait_conditions": [{"compare_type": "or", "type": "fuel_item_count_all", "condition": {"first_signal": sig("coal"), "comparator": ">", "constant": 80}}]},
                                    {"station": DEPOT, "wait_conditions": [{"compare_type": "or", "type": "inactivity", "ticks": 120}]}], "inside_interrupt": False}]}

def train(s, nose, schedule=None, fuel="coal", fuel_n=20, wagon="cargo-wagon"):
    """A train standing with its nose at the rail end, given as (x, y, h). Rolling stock centres are 7 apart."""
    x, y, h = nose; f = unit(h); ids = []
    for i in range(CARS):
        a = 3 + 7 * i; name = "locomotive" if i == 0 else wagon
        kw = {"orientation": h / 16}
        if i == 0: kw["items"] = [{"id": {"name": fuel}, "items": {"in_inventory": [{"inventory": 1, "stack": 0, "count": fuel_n}]}}]
        ids.append(s.put(name, x - f[0] * a, y - f[1] * a, 0, **kw))
    s.trains.append(([ids[0]], schedule or cargo_schedule("Tank" if wagon == "fluid-wagon" else "Cargo"))); return ids
