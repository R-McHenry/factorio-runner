"""Text for a day's page of the noodle: a knot of up to four makers round one chest."""
OFF = {"n": (0, -3), "e": (3, 0), "s": (0, 3), "w": (-3, 0)}
def knot(name, x, y, am="assembling-machine-1", chest="storage-chest", **arms):
    p = ", ".join(f"{k}={r}, n{k}={n}" for k, (r, n) in arms.items())
    out = [f"{name} = Knot<{p}, chest={chest}> @({x}, {y})"]
    for k, (r, n) in arms.items():
        dx, dy = OFF[k]; out.append(f"{name}_{k} = Assembler<entity={am}, recipe={r}> @({x+dx}, {y+dy})")
    return "\n".join(out)
