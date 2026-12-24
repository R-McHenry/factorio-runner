"""BENCH: the bow with its own belts; hub stock, power and fluid lent. words: AT SECS then variants n:fill:mag:bodyw"""
import sys; from concurrent.futures import ThreadPoolExecutor
sys.path[:0] = ["/home/runner/factorio-toolkit/challenge/ship", "/home/runner/factorio-toolkit/challenge/bench"]
from ship import *; from fit import *
def one(job):
    b, at, secs, v = job; n, fill, mag, bw = v.split(":"); n = int(n); w = 4 * n; x0 = -(w // 2); mag = {"p": "piercing-rounds-magazine", "f": "firearm-magazine", "u": "uranium-rounds-magazine"}[mag]
    h = Hull("bow"); bow(h, x0, x0 + w - 1, -25, mag); bw = int(bw); h.floor(-(bw // 2), -10, bw // 2 - 1, 19); h.put("substation", 6, -8); h.put("substation", -8, 14); engine(h, n, x0, 20)
    stock = {"railgun-ammo": 200, "explosive-rocket": 1000, mag: 1000, "repair-pack": 200, "space-platform-foundation": 400}
    o = [launch(b, h.string(), stock, KNOW, at)]; lend(b, [[x0 + 2, 20, "thruster-fuel", float(fill)], [x0 + 26, 20, "thruster-fuel", float(fill)], [x0 + 1, 22, "thruster-oxidizer", float(fill)], [x0 + 26, 22, "thruster-oxidizer", float(fill)]], (6, 8))
    t = 0; last = None
    while t < secs:
        go(b, "10s"); t += 10; topup(b, stock); r = look(b)
        r = r[0] if r else {"lost": 1}
        if r.get("lost"): break
        last = r
    r = last or {}; u = r.get("used", {}); q = max(1, t)
    return f'{v} d{at}: {"held" if t >= secs and not (not last) else "LOST"} at {t}s v {r.get("v",0):.0f} tiles {r.get("tiles")}/{len(h.tiles)} rail {r.get("n",{}).get("railgun-turret",0)} rkt {r.get("n",{}).get("rocket-turret",0)} gun {r.get("n",{}).get("gun-turret",0)} thr {r.get("n",{}).get("thruster",0)} a second: rounds {u.get("railgun-ammo",0)/q:.1f} rockets {u.get("explosive-rocket",0)/q:.1f} mags {u.get(mag,0)/q:.1f} dry {r.get("dry")} {o[0] if "bad {}" not in o[0] else ""}'
if __name__ == "__main__":
    at, secs = float(sys.argv[1]), int(sys.argv[2]); vs = sys.argv[3:]; B = ["rig", "rig2", "rig3", "rig4"]
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(lambda i: [one((B[i], at, secs, v)) for v in vs[i::4]], range(4)): print("\n".join(r), flush=True)
