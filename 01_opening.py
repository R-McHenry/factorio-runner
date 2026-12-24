"""Step 1, from the kit: the reactor plant with ONE exchanger and ONE turbine, one assembler, one furnace, one lab."""
import sys; sys.path.insert(0, 'challenge/lib')
from base import *
def plant():
    b = BP()
    r = E(b, "nuclear-reactor", -14, -16, w=5, h=5, control_behavior=dict(read_temperature=True, temperature_signal=sig("signal-T")))
    q = E(b, "requester-chest", -16, -12, **req({"uranium-fuel-cell": 1}))
    i = E(b, "inserter", -15, -12, 12, control_behavior=dict(circuit_enabled=True, circuit_condition=dict(first_signal=sig("signal-T"), comparator="<", constant=650)))
    b.wire(r, 1, i, 1)
    E(b, "inserter", -9, -12, 12); E(b, "iron-chest", -8, -12)                # spent cells out: a reactor stops at fifty
    for y in (-11, -10, -9): E(b, "heat-pipe", -14, y)
    E(b, "heat-exchanger", -15, -8, 8, w=3, h=2); E(b, "steam-turbine", -15, -6, w=3, h=5)
    E(b, "offshore-pump", -33, -33); pipes(b, [(-33, -32), (-33, -8), (-16, -8)])
    return b
def cells():
    b = BP()
    y = ROW["am1"]; E(b, "requester-chest", REQ_X, y, **req()); E(b, "inserter", INS_X, y, 12)
    E(b, "assembling-machine-1", -11, y-1, w=3, h=3); E(b, "inserter", OUT_X, y, 12); E(b, "passive-provider-chest", PRV_X, y)
    y = ROW["stone"]; E(b, "requester-chest", REQ_X, y, **req()); E(b, "inserter", INS_X, y, 12)
    E(b, "stone-furnace", -11, y-1, w=2, h=2); E(b, "inserter", -9, y, 12); E(b, "passive-provider-chest", -8, y)
    E(b, "requester-chest", -1, 27, **req()); E(b, "inserter", 0, 27, 12); E(b, "lab", 1, 26, w=3, h=3)
    c = [(0, 12), (-9, 12), (-9, 7), (-9, -1), (-11, -4), (-12, -10), (-9, 17), (-9, 22), (-1, 24)]
    poles(b, c, links=list(zip(c[:6], c[1:6]))+[(c[1], c[6]), (c[6], c[7]), (c[7], c[8])]); return b
if __name__ == "__main__":
    g = Game(sys.argv[1] if len(sys.argv) > 1 else "main"); h = Hand(g)
    # poles first: the join to the kit's grid is the wire from its pole at 8,11
    n = cells(); k = E(n, "medium-electric-pole", 8, 11); n.wire(k, 5, next(e["entity_number"] for e in n.ents if e["position"] == dict(x=.5, y=12.5)), 5)
    g.paste(n); g.paste(plant()); g.run(120); print(h.status()); print(g.clock(), h.stock())
