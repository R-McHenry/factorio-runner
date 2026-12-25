"""The one-time stock of the real run, counted from the drawings. python make_kit.py -> kit.lua (the toolkit's kickoff.lua changed) and out/orders.json (what the ship's hub asks for)."""
import json, math, os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../ship")); sys.path.insert(0, HERE)
import base64, zlib; from collections import Counter
PER = {"thruster": 5, "railgun-turret": 1, "rocket-turret": 10, "gun-turret": 50, "asteroid-collector": 10, "beacon": 20, "fusion-generator": 5, "fusion-reactor": 1, "assembling-machine-3": 25, "crusher": 10, "foundry": 5, "substation": 50, "pump": 50,
       "chemical-plant": 10, "cryogenic-plant": 5, "turbo-splitter": 25, "turbo-transport-belt": 50, "turbo-underground-belt": 50, "pipe": 200, "pipe-to-ground": 50, "space-platform-foundation": 50, "cargo-bay": 10, "railgun-ammo": 5, "explosive-rocket": 25, "firearm-magazine": 100,
       "fusion-power-cell": 50, "bulk-inserter": 50, "fast-inserter": 50, "stack-inserter": 120, "long-handed-inserter": 50, "speed-module-3": 50, "productivity-module-3": 50, "efficiency-module-3": 50, "repair-pack": 100, "solar-panel": 4, "stone-wall": 100, "fluoroketone-cold-barrel": 10}
def bill(f):
    b = json.loads(zlib.decompress(base64.b64decode(open(f).read().strip()[1:])))["blueprint"]; c = Counter()
    for e in b["entities"]:
        c[e["name"], e.get("quality", "normal")] += 1
        for i in e.get("items", []): c[i["id"]["name"], i["id"].get("quality", "normal")] += sum(q.get("count", 1) for q in i["items"]["in_inventory"])
    for t in b.get("tiles", []): c[t["name"], "normal"] += 1
    return c
SPARE = {"thruster": 40, "railgun-turret": 130, "rocket-turret": 80, "gun-turret": 40, "bulk-inserter": 200, "fast-inserter": 50, "stack-inserter": 120, "asteroid-collector": 100, "beacon": 50, "speed-module-3": 150, "productivity-module-3": 100, "efficiency-module-3": 10, "fusion-generator": 15, "fusion-reactor": 4,
         "assembling-machine-3": 50, "crusher": 20, "foundry": 40, "stone-wall": 1500, "substation": 50, "pump": 10, "long-handed-inserter": 10, "chemical-plant": 10, "cryogenic-plant": 10, "solar-panel": 6}
PLAIN = {"space-platform-foundation": 3500, "repair-pack": 3000, "turbo-transport-belt": 600, "pipe": 400, "pipe-to-ground": 100, "turbo-underground-belt": 10, "turbo-splitter": 10, "fusion-power-cell": 50}
# raw goods for the first load of ammunition, fuel and oxidizer: Nauvis' orbit has too few asteroids. (what the hub keeps, what the base has, a rocketful)
RAW = {"iron-ore": (1100, 14000, 500), "copper-ore": (140, 900, 500), "carbon": (800, 24000, 500), "sulfur": (380, 5000, 500), "ice": (280, 9000, 500), "calcite": (190, 3000, 500)}
def main():
    ship = bill(HERE + "/../ship/out/ship.txt"); one = bill(HERE + "/../ship/out/stage1.txt"); ground = bill(HERE + "/out/power.txt") + bill(HERE + "/out/silos.txt")
    more = Counter({(k, "legendary"): v for k, v in SPARE.items()}) + Counter({(k, "normal"): v for k, v in PLAIN.items()})
    total = ship + more + Counter({("firearm-magazine", "normal"): 800, ("fluoroketone-cold-barrel", "normal"): 330})
    total["fusion-power-cell", "normal"] += 0; left = total - one; first = Counter(one); first["space-platform-foundation", "normal"] += 100; left["space-platform-foundation", "normal"] -= 100
    for k in (("fluoroketone-cold-barrel", "normal"), ("firearm-magazine", "normal")): first[k] += left.pop(k)
    ls = lambda c: [dict(name=n, quality=q, count=v, per=PER[n]) for (n, q), v in sorted(c.items()) if v > 0]
    rockets = sum(math.ceil(v / PER[n]) for c in (first, left) for (n, q), v in c.items()); rockets += sum(math.ceil(1.5 * t / w) for w, t, p in RAW.values()); parts = 50 * (rockets + 25)
    json.dump(dict(first=ls(first), rest=ls(left), wake=[dict(name='fluoroketone-cold-barrel', quality='normal', count=120, per=10), dict(name='firearm-magazine', quality='normal', count=800, per=100)], care=[dict(name='fluoroketone-cold-barrel', quality='normal', count=30, per=10), dict(name='firearm-magazine', quality='normal', count=800, per=100)], raw=[dict(name=n, quality="normal", count=w, per=p) for n, (w, t, p) in RAW.items()], rockets=rockets), open(HERE + "/out/orders.json", "w"), indent=0)
    kit = total + ground + Counter({("low-density-structure", "normal"): parts, ("processing-unit", "normal"): parts, ("rocket-fuel", "normal"): parts, ("space-platform-starter-pack", "normal"): 1, ("fluoroketone-cold-barrel", "normal"): 80, ("fusion-power-cell", "normal"): 10, ("roboport", "normal"): 1, ("storage-chest", "normal"): 4}) + Counter({(n, "normal"): t for n, (w, t, p) in RAW.items()})
    for k in list(kit): kit[k] += 0 if "rocket" in k[0] and k[0] != "rocket-turret" else max(2, min(50, kit[k] // 10))      # a margin: the hub's own building orders come on top of the list
    kit['stack-inserter', 'legendary'] += 400      # silos share out a small rest among themselves and none ever fills: leave plenty on the ground
    src = open("/home/runner/factorio-toolkit/fk/library/kit/kickoff.lua").read()
    i, j = src.index("local KIT = {"), src.index("local ON ="); know = open(HERE + "/know.json").read()
    src = src[:i] + "local KIT = {" + ",\n  ".join(f"{{'{n}', {v}, '{q}'}}" for (n, q), v in sorted(kit.items())) + "}\n" + src[j:]
    src = src.replace("name = k[1], count = left}", "name = k[1], count = left, quality = k[3]}").replace("local ROBOTS = {{'construction-robot', 50}, {'logistic-robot', 50}}", "local ROBOTS = {{'construction-robot', 100}, {'logistic-robot', 250}}")
    chests = ", ".join("{%s, %s}" % (x + .5, y + .5) for y in (4, 5, 6, 7, 8, 9, 10, 13, 14, 15, 16, 17, 18, 19) for x in (1, 2, 3, 4)); a = src.index("local CHESTS = "); b = src.index("\n", a); src = src[:a] + "local CHESTS = {" + chests + "}" + src[b:]
    src = src.replace("local e = S.create_entity{name = 'storage-chest', position = c, force = F,", "local e = S.create_entity{name = 'storage-chest', quality = 'legendary', position = c, force = F,")
    a = src.index("for _, name in ipairs(ON) do"); b = src.index("F.reset_technology_effects()")
    src = src[:a] + "-- run 26: the research is given, once, at the start\nF.research_all_technologies()\nfor n, l in pairs(helpers.json_to_table('" + know.strip() + "')) do F.technologies[n].level = l + 1 end\n" + src[b:]
    src = "-- Run 26: a copy of fk/library/kit/kickoff.lua, written by make_kit.py. Changed: the research, the stock (one time, counted from the drawings), robots and chests.\n" + src
    open(HERE + "/kit.lua", "w").write(src); print("rockets", rockets, "rocket parts for", parts // 50, "items", sum(kit.values()))
main()
