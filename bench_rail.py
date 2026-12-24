"""The bench: a line with a loop at both ends and a tee in the middle; ore and coal loads, two drops, a depot. Free items."""
from railkit import *
from railkit import _T
import sys
s = Sheet()
noses = {}
# outgoing lane east along y=1, incoming along y=-3
t = Turtle(s, -100, 1, 4)
noses["depot"] = layby(t, 3, names=[DEPOT] * 3)
lane(t, 32); noses["load_fe"] = layby(t, 1)
J = tee(s, t.x, t.y); far = J["on"]
lane(far, 32); noses["load_coal"] = layby(far, 1)
lane(far, 32)
inc = loop(far); assert (inc.x, inc.y, inc.h) == (far.x, far.y - 4, 12), (inc, far)
inc.signal(); noses["drop_fe"] = layby(inc, 1)
back(inc, J["in_far"][:2])
w = J["back"]; lane(w, 32); noses["drop_coal"] = layby(w, 1)
back(w, (-100, -3)); w.signal()
home = loop(w); assert (home.x, home.y, home.h) == (-100, 1, 4), home
b = J["branch"]; lane(b, 32); b.signal(); br = loop(b); br.signal(); back(br, J["in_branch"][:2])
station(s, noses["load_fe"][0], "iron-ore", "load"); station(s, noses["load_coal"][0], "coal", "load")
station(s, noses["drop_fe"][0], "iron-ore", "drop", keep=2); station(s, noses["drop_coal"][0], "coal", "drop", keep=2)
tr = Sheet()
for n in noses["depot"]: train(tr, n)
if __name__ == "__main__":
    print(noses); print(s.bill())
    json.dump({"rail": s.string(), "trains": tr.string()}, open("/tmp/bench_rail.json", "w"))
    print({k: len(v) for k, v in json.load(open("/tmp/bench_rail.json")).items()})
