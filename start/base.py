"""The ground base of the real run: one fusion set, sixteen rocket silos fed from requester chests, four more roboports.
   python base.py -> out/power.txt (plant, pasted first) and out/silos.txt (pasted when the plant runs). Tile coordinates are the map's own."""
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../ship"))
from hull import *; from ship import made, ENDS, S3, E3, P3
def ask(h, x, y, **want): h.put("requester-chest", x, y, q="normal", request_filters=dict(sections=[dict(index=1, filters=[dict(index=i + 1, name=k.replace("_", "-"), quality="normal", comparator="=", count=v) for i, (k, v) in enumerate(want.items())])]))
def base():
    h = Hull("Pad", hub=False); h.floor(-40, -8, 30, 84); h.tiles -= {(x, y) for x in range(1, 24) for y in range(1, 24)}
    for x in range(1, 24):
        for y in range(1, 24):
            if (x, y) not in ((4, 11), (5, 11), (4, 12), (5, 12)): h.cell[x, y] = "kit"
    h.tiles |= {(4, 11), (5, 11), (4, 12), (5, 12)}; h.put("substation", 4, 11); h.put("substation", -12, 14)
    X, Y = -34, 0; P = {"cool": made(h, "cryogenic-plant", -14, 0, "fluoroketone-cooling", [(S3, 4), (E3, 4)], S)}
    h.put("fusion-reactor", X + 5, Y + 1, E, fuel=("fusion-power-cell", 10))
    for i in (0, 1): h.put("fusion-generator", X, Y + 3 * i, W); h.put("fusion-generator", X + 11, Y + 3 * i, E)
    hot = [h.ports(x, Y + 3 * i, 5, 3, d, "hot", [(-1, -3), (1, -3)]) for x, d in ((X, W), (X + 11, E)) for i in (0, 1)]; cold = [h.ports(X + 5, Y + 1, 6, 6, E, "cold", [(-3.5, 1.5), (3.5, 1.5), (-3.5, -1.5), (3.5, -1.5)])]
    barrel = (made(h, "assembling-machine-3", -14, 9, "empty-fluoroketone-cold-barrel", [(S3, 1)])["cold"]); ask(h, -10, 10, fluoroketone_cold_barrel=20); h.hand(-11, 10, W, "fluoroketone-cold-barrel"); h.hand(-15, 10, W, "barrel"); h.put("storage-chest", -16, 10, q="normal")
    b = (-38, -6, -4, 20); h.join("cold", P["cool"]["cold"], *cold, box=b); h.join("cold", barrel, box=b);      # on its own: it must meet the pipes, not another mouth of the plant
    h.join("hot", *hot, P["cool"]["hot"], box=b)
    one = len(h.ents)
    for row, (sy, hy, cy) in enumerate(((26, 35, 36), (42, 41, 40), (52, 61, 62), (68, 67, 66))):
        for i in range(4):
            x = -20 + 11 * i; h.put("rocket-silo", x, sy, mods=[(S3, 4)], use_transitional_requests=True, transitional_request_index=0)
            for k in (2, 6): ask(h, x + k, cy, low_density_structure=100, processing_unit=100, rocket_fuel=100); h.hand(x + k, hy, N if row % 2 == 0 else S, name="bulk-inserter")
    for x in (-26, 25):
        for y in (36, 62): h.put("roboport", x, y, q="normal")
    return h, one
if __name__ == "__main__":
    h, one = base(); n = len(h.ents); h.power(box=(-40, -8, 29, 83)); subs = h.ents[n:]; alls = h.ents; os.makedirs(HERE + "/out", exist_ok=True)
    west = [e for e in subs if e["position"]["y"] < 24]; east = [e for e in subs if e not in west]
    for f, es in (("power", alls[:one] + west), ("silos", alls[one:n] + [e for e in alls if e["name"] == "substation"])): h.ents = es; open(f"{HERE}/out/{f}.txt", "w").write(h.string(tiles=False)); print(f, len(es), "pieces")
    h.ents = alls; print(h.show())
