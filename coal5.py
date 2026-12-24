"""coal5.py: the coal under the labs' western edge (some 45k). Two labs and a dead drill go; three drills east of a new belt at x=53, which dives under the labs' ring to the station's line. The drills stop while the store's own coal is over 3000, as every gate here."""
import json
J = lambda v: "'" + json.dumps(v, separators=(",", ":")) + "'"
c = J({"first_signal": {"type": "item", "name": "coal"}, "comparator": "<", "constant": 3000})
L = ["fkp 3 coal5"]
for n, y in enumerate((49, 52, 55)): L.append(f"e c/d{n} electric-mining-drill 55,{y} W connect_to_logistic_network=true logistic_condition={c}")
for y in range(57, 48, -1): L.append(f"e c/b{y} transport-belt 53,{y} N")
L += ["e c/u0 underground-belt 53,48 W ug=in", "e c/u1 underground-belt 50,48 W ug=out", "e c/v0 transport-belt 49,48 N", "e c/v1 transport-belt 49,47 N", "e c/p medium-electric-pole 57,52", "e c/p0 medium-electric-pole 60,52", "w 0 copper c/p c/p0"]
open("out/coal5.fkp", "w").write("\n".join(L) + "\n")
