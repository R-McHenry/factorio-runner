"""what the guns aim at, and research, on one hull (13 engines, RRG, 3 rails a side aft). Rows of KEY=VALUE variants, each three times in one bench: how long does it live?
   words: AT SECS then variants like 'n=13,rows=RRG,rail=bh,rkt=bms,spd=8,expl=14,fill=1'"""
from try6 import *
Z = {"b": "big", "h": "huge", "m": "medium", "s": "small"}
def life(job):
    bench, at, secs, v = job; o = dict(n="13", rows="RRG", rail="hb", rkt="ms", gun="ms", spd="8", expl="14", phys="13", dmg="1", fill="1", side="3", rep="2", las="13", mag="uranium"); o.update(x.split("=") for x in v.split(",") if x)
    k = know(int(o["spd"]), int(o["dmg"]), int(o["phys"]), int(o["las"]), int(o["expl"])); names = lambda a: [Z[c] for c in a]
    ships = [whole(f"{i}", at, int(o["n"]), o["rows"], int(o["side"]), float(o["fill"]), raim=names(o["rkt"]), gaim=names(o["gun"]), aim=names(o["rail"]) or None, mag=o['mag'] + '-rounds-magazine') for i in range(int(o["rep"]))]
    out = fly(bench, ships, k, secs, 10); lived = [int(l.split("LOST@")[1].split("s")[0]) if "LOST" in l else secs for l in out]
    g = lambda key: [l.split(key)[1].split()[0] for l in out]
    return f'{v:42} lived {lived} v {g(" v ")} rail {g(" rail ")} rounds/s {g("rounds/s ")} rkt/s {g("rkt/s ")} mags/s {g("mags/s ")}'
if __name__ == "__main__":
    at, secs = float(sys.argv[1]), int(sys.argv[2]); vs = sys.argv[3:]; B = ["rig", "rig2", "rig3", "rig4"]
    def lane(i): return [life((B[i], at, secs, v)) for v in vs[i::4]]
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(lane, range(4)): print("\n".join(r), flush=True)
