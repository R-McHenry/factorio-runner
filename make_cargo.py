"""What goes to Fulgora, trip by trip, counted off the drawings themselves (a pole two drawings share counts once): out/cargo_fulgora.lua"""
from collections import Counter
def items(*names):
    seen, C = set(), Counter()
    for n in names:
        ox = oy = 0
        for l in open(f"out/{n}.fkp"):
            w = l.split()
            if w[:1] == ["inst"]: ox, oy = map(int, w[w.index("origin") + 1].split(","))
            if w[:1] == ["e"]:
                k = (w[2], w[3], ox, oy)          # places are the world's own
                if k not in seen: seen.add(k); C[w[2]] += 1
    return C
YARD = items("f_rods", "f_yard"); ALL = items("f_rods", "f_yard", "f_works", "f_scrap", "f_scrap2", "f_makers", "f_steam")
T1 = YARD + Counter({"construction-robot": 50, "logistic-robot": 100, "medium-electric-pole": 5})
T2 = ALL - YARD
for k in ("electromagnetic-plant", "recycler"): T2.pop(k, 0)
T2 += Counter({"medium-electric-pole": 5, "fast-inserter": 2, "pipe": 0, "construction-robot": 50, "electric-mining-drill": 1})
T3 = Counter({"recycler": ALL["recycler"], "repair-pack": 50})
T4 = items("f_silo") + Counter({"rocket-fuel": 200})
def lua():
    q = lambda C: "{" + ", ".join(f'["{k}"] = {v}' for k, v in sorted(C.items())) + "}"
    head = 'local PLANET = "fulgora"\nlocal TRIPS = {' + ",\n  ".join(f'["{i}"] = {q(T)}' for i, T in (("1", T1), ("2", T2), ("3", T3), ("4", T4))) + '}\nlocal FROM = {["electromagnetic-science-pack"] = "fulgora"}\n'
    open("out/cargo_fulgora.lua", "w").write(head + open("lua/cargo.lua").read())
    head = 'local PLANET = "nauvis"\nlocal TRIPS = {["all"] = {["space-science-pack"] = 4000, ["electromagnetic-science-pack"] = 2000}, ["em"] = {["electromagnetic-science-pack"] = 2000}}\nlocal FROM = {["electromagnetic-science-pack"] = "fulgora"}\n'
    open("out/cargo_nauvis.lua", "w").write(head + open("lua/cargo.lua").read())
if __name__ == "__main__":
    for i, T in enumerate((T1, T2, T3, T4)): print(i + 1, dict(T))
    lua(); print("swallow", dict(items("swallow")))
