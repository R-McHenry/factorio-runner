"""s19: efficiency modules into what stands: the drills, the recyclers, the makers, the electromagnetic plants. The same pieces again, each asking for its modules."""
import json
from lib import *
INV = {REC: (4, 3), "electric-mining-drill": (2, 3), A2: (4, 2), "electromagnetic-plant": (4, 3), CHEM: (4, 3)}
def ask(name, mod="efficiency-module", n=None):
    inv, k = INV[name]; k = n or k
    return json.dumps([{"id": {"name": mod}, "items": {"in_inventory": [{"inventory": inv, "stack": i} for i in range(k)]}}], separators=(",", ":"))
def again(out, files, kinds, skip=()):
    """the pieces of KINDS in layouts already drawn, again, with modules"""
    import shlex
    L = Lay(out); seen = set()
    for f in files:
        for l in open(os.path.join(OUT, f + ".fkp")):
            p = shlex.split(l)
            if p[0] != "e" or p[2] not in kinds: continue
            x, y = map(int, p[3].split(",")); d = "N"; at = {}
            for w in p[4:]:
                if "=" in w: a, v = w.split("=", 1); at[a] = v
                else: d = w
            if (x, y) in seen or (x, y) in skip: continue
            seen.add((x, y)); at["items"] = ask(p[2]); L.add(p[2], x, y, d, **at)
    n = sum(INV[e[1]][1] for e in L.ents); L.write(); print(out, "wants", n, "modules")
if __name__ == "__main__":
    again("_s19a_drills", ["s3a_drills", "s3b_drills", "s5a_scrap"], ("electric-mining-drill",))
    again("_s19b_rec", ["s1_ring", "s5a_scrap", "s8a_scrap", "s4a_void"], (REC,))
    again("_s19c_emp", ["s15_em"], ("electromagnetic-plant",))
    again("_s19d_am", ["s8b_am2", "s10_blue"], (A2,))
