"""Gleba's biochambers: four cells in a row at y=20 (chest, hand, machine, hand, chest) and the hub's other two arms. Writes out/bio_egg.fkp (breeding first, with its water), out/bio_rest.fkp, out/bio_hub.fkp."""
from make_gleba import *
def cell(d, x, recipe, asks, cap, way="N", y=20):
    out = {"nutrients-from-yumako-mash": "nutrients"}.get(recipe, recipe)
    d.put("c", "requester-chest", x - 3, y, attrs=asks_attr(asks)); d.put("c", "inserter", x - 2, y, "W"); d.put("c", "biochamber", x, y, way, f"recipe={recipe}")
    d.put("c", "inserter", x + 2, y, "W", limit_attr(out, cap)); d.put("c", "passive-provider-chest", x + 3, y)
egg = Draw("ba_"); rest = Draw("bb_"); h = Draw("bc_")
cell(egg, 28, "pentapod-egg", {"pentapod-egg": 1, "nutrients": 60}, 12, "S"); egg.put("c", "substation", 32, 19)
for y in range(22, 41): egg.put("w", "pipe", 29, y)
for x in range(30, 40): egg.put("w", "pipe", x, 40)
egg.put("w", "offshore-pump", 39, 41, "S")
cell(rest, 12, "nutrients-from-yumako-mash", {"yumako-mash": 40, "nutrients": 10}, 200); cell(rest, 20, "agricultural-science-pack", {"pentapod-egg": 4, "bioflux": 20, "nutrients": 10}, 4000)
cell(rest, 4, "bioflux", {"yumako-mash": 60, "jelly": 48, "nutrients": 10}, 200); rest.put("c", "substation", -3, 23)
arm(h, "g", 20, 0, "W", "yumako-processing", 300, machine="assembling-machine-2", item="yumako-mash"); arm(h, "g", 20, 0, "S", "biochamber", 2, machine="assembling-machine-2")
if __name__ == "__main__":
    for n, dr in (("bio_egg", egg), ("bio_rest", rest), ("bio_hub", h)):
        l = dr.layout(); print(n, list(invariant_clash(l))[:3]); save(l, n)
