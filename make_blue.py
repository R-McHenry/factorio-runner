"""Blue science by the router: blue.fk -> out/blue.fkp"""
import fac, time; from fac import *
g = GROUND; P = [(c, d) for c, d in pump_places(g) if -30 <= c[0] <= -14 and -52 <= c[1] <= -38]
cells = lambda n: {tuple(c) for l in [read_layout(f'{OUT}/{n}.fkp')] for e in l.entities.values() for c in l.cells(CAT, e)}
off = set(HARD)
for n in "plant kit op_frame port_ne h3a h3b h3c block_belts stone1 labs8 labs16 fe1 h1_gear h1_am h1_circ h1_furn".split(): off |= cells(n)
for y in range(-14, 1): off |= {(1, y), (3, y)}
off -= {(1, -13), (3, -13)}
best = min(P, key=lambda p: abs(p[0][0] + 14) + abs(p[0][1] + 44)); print("pump", best)
src = open(HERE + "/blue.fk").read().replace("PUMP", f"{best[0][0]}, {best[0][1]}, rot {best[1] // 4}"); open("/tmp/blue.fk", "w").write(src)
force(research=["logistics", "automation-2", "fast-inserter", "oil-gathering", "fluid-handling", "steel-processing"])
d = elaborate("/tmp/blue.fk"); t = asks(d); t0 = time.time()
r = route(d, standing_layout(d), t, options=Options(keep_off=frozenset(off), effort=Scoped(Effort(ground=True, lanes=True, inserters=("inserter", "long-handed-inserter"))))); print("route", round(time.time() - t0, 1), "s")
j = judge(d, r.layout, t, routed=r); print(j.verdict)
for f in j.findings:
    if not f.warning: print(f.code, f.where, f.msg[:200])
c = place_poles(r.layout, pole="medium-electric-pole", keep_off=frozenset(off)); lay = merge(r.layout, c.layout); print([f.msg[:160] for f in c.findings][:5])
write_layout(lay, OUT + "/blue.fkp"); b = {}
for e in lay.entities.values(): b[e.name] = b.get(e.name, 0) + 1
print(b)
# first standing: the small assemblers do every solid recipe; the bigger ones take their places later
open(OUT + "/blue1.fkp", "w").write(open(OUT + "/blue.fkp").read().replace("assembling-machine-2", "assembling-machine-1"))
