import sys; sys.path.insert(0, "."); sys.path.insert(0, "challenge")
from fk.api import *
force(research=["fluid-handling", "logistics", "automation-2", "fast-inserter", "plastics", "sulfur-processing", "advanced-oil-processing", "lubricant", "calcite-processing", "oil-processing"])
d = elaborate("challenge/fk/oil.fk"); t = asks(d)
r = route(d, standing_layout(d), t, options=Options(effort=Scoped(Effort(lanes=True, ground=True))))
j = judge(d, r.layout, t, routed=r)
print(j.verdict)
for f in j.findings:
    if not f.warning: print(f.code, f.where, str(f.msg)[:200])
write_layout(r.layout, "challenge/out/oil.fkp")
