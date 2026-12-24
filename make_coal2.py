"""The second coal pits on Vulcanus: the first eight drills were dry at 57 hours. The belt y=82 goes on west to x=-49. Writes out/coal2.fkp, out/coal2_poles.fkp."""
from isle import *
d = Draw("k2_")
for x in range(-49, -22): d.put("k", "transport-belt", x, 82, "E")
for x in range(-26, -50, -4): d.put("k", "electric-mining-drill", x, 80, "S", "resource=coal"); d.put("k", "electric-mining-drill", x, 84, "N", "resource=coal")
p = Draw("k3_")
for x in (-24, -28, -36, -44): p.put("p", "medium-electric-pole", x, 80)
p.put("p", "medium-electric-pole", -18, 80)      # the old line's last pole: the wires must meet it
save(d.layout(), "coal2"); t = p.text(); k = ["+w/k3_p_%d" % n for n in (4, 0, 1, 2, 3)]
open(os.path.join(OUT, "coal2_poles.fkp"), "w").write(t + "".join(f"w 0 copper {a} {b}\n" for a, b in zip(k, k[1:])))
