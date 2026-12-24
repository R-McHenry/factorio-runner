"""flab.py: six labs on Fulgora beside the landing pad (at (-16,-89)), each with a chest that asks the robots for the five packs; the hands work while more than 20 electromagnetic packs lie in the store."""
import json
exec(open("fsilo.py").read().split("a = S(\"flube\")")[0])
s = S("flab"); g = G("electromagnetic-science-pack", 20, ">")
packs = {f"{n}-science-pack": 30 for n in ("automation", "logistic", "chemical", "space", "electromagnetic")}
for x in (-24, -20, -16):
    for lab, hand, chest, d in ((-81, -83, -84, "N"), (-77, -75, -74, "S")):
        s.e("lab", x, lab); s.e("inserter", x, hand, d + " " + g); s.e("requester-chest", x, chest, Q(packs))
p = [s.e("medium-electric-pole", *q) for q in ((-26, -82), (-22, -83), (-18, -83), (-22, -75), (-18, -75))]
s.w(p[0], p[1]); s.w(p[1], p[2]); s.w(p[1], p[3]); s.w(p[3], p[4]); s.write()
