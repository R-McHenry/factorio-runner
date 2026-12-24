"""ship.py: the Kite, which goes to the planets. Its hull is the toolkit's own drawing (spine/swallow); what each thing answers to is this run's: the hub's count, on one red wire,
gates every crusher, collector, furnace, plant and press. Two solar panels gave way to poles, for nobody here makes a substation."""
from station import *
def ship(w, ore=500, rounds=1000):
    st = "ship"; l = read_layout("../spine/out/swallow.fkp"); way = {0: "N", 4: "E", 8: "S", 12: "W", None: "N"}
    prod = {"metallic-asteroid-crushing": ("iron-ore", "<", ore), "carbonic-asteroid-crushing": ("carbon", "<", 150), "oxide-asteroid-crushing": ("ice", "<", 250), "ice-melting": ("ice", ">", 0), "thruster-fuel": ("carbon", ">", 0), "thruster-oxidizer": ("iron-ore", ">", 0), "firearm-magazine": ("firearm-magazine", "<", rounds)}
    chunk = lambda *k: [c + "-asteroid-chunk" for c in k]
    coll = {1: (chunk("metallic", "oxide"), ("iron-ore", "<", ore)), 4: (chunk("carbonic", "oxide"), ("ice", "<", 250)), 7: (chunk("metallic", "carbonic"), ("carbon", "<", 150))}
    with w.stage(st):
        for k, e in sorted(l.entities.items()):
            x, y = l.xy(e); a = {p: (json.loads(v) if isinstance(v, str) and v[:1] in "[{" else v) for p, v in dict(e.attrs).items() if p != "items"}; kw = {}
            if e.name == "substation" or e.name == "solar-panel" and (x, y) in ((-6, 15), (5, 15)): continue
            if e.name == "medium-electric-pole": w.pole(x, y, "hub"); continue
            if e.name == "crusher" or "recipe" in a: kw = dict(on=prod[a["recipe"].split("@")[0]], wire="red:hub"); a["recipe"] = a["recipe"].split("@")[0]
            elif e.name == "electric-furnace": kw = dict(on=("iron-plate", "<", 400), wire="red:hub")
            elif e.name == "asteroid-collector": f, c = coll[x]; kw = dict(on=c, wire="red:hub"); a["chunk-filter"] = f
            elif a.get("circuit_enabled"): kw = dict(wire="red:hub")
            w.put(e.name, x, y, way[l.dir(e)], **a, **kw)
        for x, y in ((-6, 15), (5, 15), (0, 12), (11, -12)): w.pole(x, y, "hub")
    return w
if __name__ == "__main__":
    w = ship(World()); w.write(); print(w.bill("ship"), "floor", floor(w, "ship"))
    print(sorted(str(e.attrs) for e in w.ents.values() if "made" in e.key or e.attrs.get("circuit_condition"))[:3])
