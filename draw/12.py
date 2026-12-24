from fit import Site
import io, contextlib, re
S = Site('s12'); S.trees = set()
A = "Assembler<entity=assembling-machine-2, recipe="
def ams(name, recipe, n, near, m=2):
    ps = [S.am(near, m) for _ in range(n)]
    print("\n".join(f"{name}{i+1} = {A}{recipe}> @({x}, {y})" for i, (x, y) in enumerate(ps))); return [f"{name}{i+1}" for i in range(n)]
f = lambda ns, p="feed", r="": ", ".join(f"{n}.{p}{r}" for n in ns)
print("# --- day 13: copper from the north; circuits, red circuits; the home copper is nearly dug out")
for i, p in enumerate(((36, -106), (36, -154), (36, -200))):
    S.ports.append(p); x, y = S.fit((-2, -2, 1, 1), p, 1); S.ports[-1] = (x, y); print(f"rp_n{i+1} = Port @({x}, {y})")
o = io.StringIO()
with contextlib.redirect_stdout(o): outs = S.mine("cu_n", "copper-ore", 5, (24, -212), flip=True, least=16) if 0 else S.mine("cu_na", "copper-ore", 4, (18, -215), least=14) + ", " + S.mine("cu_nb", "copper-ore", 4, (18, -208), least=14)
d = o.getvalue().strip()
import sys; print(d, file=sys.stderr)
