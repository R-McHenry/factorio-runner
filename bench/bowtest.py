"""BENCH: the bow with its own belts; hub stock, power and fluid lent. words: AT SECS then variants n:fill:mag:bodyw"""
import sys; from concurrent.futures import ThreadPoolExecutor
sys.path[:0] = ["/home/runner/factorio-toolkit/challenge/ship", "/home/runner/factorio-toolkit/challenge/bench"]
from ship import *; from fit import *
CH = r"""local w=helpers.json_to_table('%s') for _,p in pairs(game.forces.player.platforms) do for _,c in pairs(p.surface.find_entities_filtered{name="steel-chest"}) do local h=p.surface.find_entities_filtered{type="ammo-turret",position=c.position,radius=4.2} local best,bd for _,t in pairs(h) do local d=(t.position.x-c.position.x)^2+(t.position.y-c.position.y)^2 if not bd or d<bd then best,bd=t,d end end local a=best.name=="railgun-turret" and "railgun-ammo" or best.name=="rocket-turret" and "explosive-rocket" or "firearm-magazine" c.insert{name=a,count=w[a] or 4000} end end"""
SP = r'''for _,p in pairs(game.forces.player.platforms) do local h=p.hub.get_inventory(1) for _,w in pairs(helpers.json_to_table('%s')) do h.insert{name=w[1],count=w[2],quality='legendary'} end end'''
def shoulders(h, x0, x1, y, kinds, mag):
    """bench: guns on the engines' shoulders, rows ending at y, from the outside in; each with a chest of its own. r rail outward, k launcher, g gun, w walls"""
    from hull import E, W, N
    for sx in (-1, 1):
        yy = y
        for k in kinds:
            if k == "r":
                a = x0 if sx < 0 else x1 - 4; h.put("railgun-turret", a, yy - 2, W if sx < 0 else E, **aim("huge", "big")); i = a + 5 if sx < 0 else a - 1; h.hand(i, yy - 1, W if sx < 0 else E, name="bulk-inserter"); h.put("steel-chest", i - sx, yy - 1, q="normal"); yy -= 3
            if k == "k":
                for j in (0, 1):
                    a = x0 + 3 * j if sx < 0 else x1 - 2 - 3 * j; h.put("rocket-turret", a, yy - 2, **aim("medium", "big", "small")); h.hand(a + 1, yy - 3, 8, name="bulk-inserter"); h.put("steel-chest", a + 1, yy - 4, q="normal")
                yy -= 5
            if k == "g":
                for j in (0, 1, 2):
                    a = x0 + 2 * j if sx < 0 else x1 - 1 - 2 * j; h.put("gun-turret", a, yy - 1, **aim("medium", "small")); h.hand(a, yy - 2, 8, name="fast-inserter"); h.put("steel-chest", a, yy - 3, q="normal")
                yy -= 4
            if k == "w":
                for j in range(8): h.put("stone-wall", x0 + j if sx < 0 else x1 - j, yy)
                yy -= 1
        h.floor(x0 if sx < 0 else 0, yy, -1 if sx < 0 else x1, y)
    h.put("substation", -14, 6); h.put("substation", 12, 6)
def one(job):
    b, at, secs, v = job; n, fill, mag, bw, sh, bo, ln, sk = (v + ":::::").split(":")[:8]; n = int(n); w = 4 * n; x0 = -(w // 2); mag = {"p": "piercing-rounds-magazine", "f": "firearm-magazine", "u": "uranium-rounds-magazine"}[mag]
    h = Hull("bow"); BW = int(bo or w); bow(h, -(BW // 2), BW - BW // 2 - 1, -25, mag, [int(c) for c in sk]); bw = int(bw); L = int(ln or 19); h.floor(-(bw // 2), -10, bw // 2 - 1, L); shoulders(h, x0, x0 + w - 1, L, sh, mag); h.put("substation", 6, -8); h.put("substation", -8, 9); engine(h, n, x0, L + 1)
    stock = {"railgun-ammo": 200, "explosive-rocket": 1000, mag: 1000, "repair-pack": 200, "space-platform-foundation": 400}; spare = [("thruster", 12), ("railgun-turret", 4), ("rocket-turret", 6), ("gun-turret", 10), ("bulk-inserter", 10), ("fast-inserter", 10)]
    o = [launch(b, h.string(), stock, KNOW, at)]; lend(b, [[x0 + 2, L + 1, "thruster-fuel", float(fill)], [x0 + 26, L + 1, "thruster-fuel", float(fill)], [x0 + 1, L + 3, "thruster-oxidizer", float(fill)], [x0 + 26, L + 3, "thruster-oxidizer", float(fill)]], (6, 8))
    lua(b, CH % json.dumps({**{k: 480 for k in ("railgun-ammo",)}, "explosive-rocket": 4000, mag: 4000}), "ch")
    lua(b, SP % json.dumps(spare), "sp"); eng = []
    t = 0; last = None
    while t < secs:
        go(b, "10s"); t += 10; topup(b, stock); r = look(b)
        r = r[0] if r else {"lost": 1}
        if r.get("lost"): break
        last = r; eng.append(r['n'].get('thruster', 0))
    r = last or {}; u = r.get("used", {}); q = max(1, t)
    return f'{v} d{at}: {"held" if t >= secs and not (not last) else "LOST"} at {t}s v {r.get("v",0):.0f} tiles {r.get("tiles")}/{len(h.tiles)} rail {r.get("n",{}).get("railgun-turret",0)} rkt {r.get("n",{}).get("rocket-turret",0)} gun {r.get("n",{}).get("gun-turret",0)} thr {r.get("n",{}).get("thruster",0)} a second: rounds {u.get("railgun-ammo",0)/q:.1f} rockets {u.get("explosive-rocket",0)/q:.1f} mags {u.get(mag,0)/q:.1f} dry {r.get("dry")} engines {eng} thrusters left {r.get("hold",{}).get("thruster",0)} floor {r.get("hold",{}).get("space-platform-foundation",0)} rails {r.get("hold",{}).get("railgun-turret",0)} {o[0] if "bad {}" not in o[0] else ""}'
if __name__ == "__main__":
    ats, secs = [float(a) for a in sys.argv[1].split(",")], int(sys.argv[2]); vs = sys.argv[3:]; B = ["rig", "rig2", "rig3", "rig4"]
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(lambda i: [one((B[i], a, secs, v)) for a, v in [(a, v) for v in vs for a in ats][i::4]], range(4)): print("\n".join(r), flush=True)
