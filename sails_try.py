"""Turns the three plants of sails.fk every way until the pipes route; writes the first that does."""
import re, io, contextlib, itertools
import make_raft as M
src = open("sails.fk").read(); best = None
for ra, rb, rc, oy in itertools.product((0, 2), (0, 2), (0, 2), (4, 5)):
    if oy == 5: continue
    t = re.sub(r"@\(-7, -5[^)]*\)", f"@(-7, -5, rot {ra})", src); t = re.sub(r"@\(-7, 0[^)]*\)", f"@(-7, 0, rot {rb})", t); t = re.sub(r"@\(-7, 4[^)]*\)", f"@(-7, 4, rot {rc})", t)
    open("sails.fk", "w").write(t); b = io.StringIO()
    M.isle.HARD, M.isle.ROCKS, M.isle.RESERVED = set(), set(), set()
    with contextlib.redirect_stdout(b): M.isle.routed("sails.fk", "p_", M.both, window=(-11, -8, 7, 26), hands=("inserter",), reserve=False)
    ok = "complete=True" in b.getvalue(); print(ra, rb, rc, ok, [l[:300] for l in b.getvalue().split("\n") if "unrouted" in l and "Verd" not in l])
    if ok: break
