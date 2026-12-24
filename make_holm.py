"""make_holm.py: the router lays the pipes of holm.fk on the island's free ground; out/holm_raw.fkp."""
import sys, io, contextlib; sys.path.insert(0, "..")
from fk.api import *
import sieve
with contextlib.redirect_stdout(io.StringIO()): w = sieve.all_sieve()
force(research="all")
d = elaborate("holm.fk"); print([f.msg for f in d.findings][:9])
X = {(x, y) for x in range(-70, -5) for y in range(-150, -90)}
mach = {c for (x, y, a, b) in ((-44,-110,2,1), (-37,-110,2,1), (-30,-110,2,1), (-23,-110,2,1)) for c in [(x + i, y + j) for i in range(-a, b + 1) for j in range(-a, b + 1)]}
off = {c for c in X if c in w.hard or c in w.at and w.at[c].name not in ("lightning-rod",)} | {(x, y) for x in range(-70, -47) for y in range(-150, -90)}
import holm_hands; off |= holm_hands.cells()
off -= {(-20, -118)}
t = asks(d); r = route(d, standing_layout(d), t, options=Options(keep_off=frozenset(off), effort=Scoped(Effort(ground=True, lanes=True))))
j = judge(d, r.layout, t, routed=r); print(j.verdict)
for f in j.findings:
    if not f.warning: print(f.code, f.where, f.msg[:200])
write_layout(r.layout, "out/holm_raw.fkp")
