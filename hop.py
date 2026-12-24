"""Plan lines for a bench changing its trade: the old hand goes home with whatever it holds, a new one comes."""
ROT = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}; HAND = {0: "W", 1: "N", 2: "E", 3: "S"}
BENCH = {"b1": (24, 3, 0), "b2": (26, 8, 1), "b3": (31, 20, 2), "b4": (24, 26, 0), "b5": (30, 31, 2)}
_n = [0]
def hop(b, recipe, **ask):
    x, y, r = BENCH[b]; dx, dy = ROT[r]; _n[0] += 1; h = f"h{_n[0]}"
    req = " ".join(f"{k.replace('_', '-')}={v}" for k, v in ask.items())
    return f"""  decon {x+dx},{y+dy},{x+dx},{y+dy}
  recipe @{x+3*dx},{y+3*dy} assembling-machine-1 {recipe}
  at +30s
  {h}: paste inserter @{x+dx},{y+dy} {HAND[r]} ghosts
  when built {h}
  request @{x},{y} requester-chest {req}
"""
