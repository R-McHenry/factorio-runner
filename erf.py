"""erf.py: rocket fuel in the east, where light oil is spare (a bench on the light-oil tank's free port, solid fuel from the store), and a second way into the home silo: a chest that asks the store for rocket fuel, blue chips and structure.
The bench works while the store holds under 200 rocket fuel; the silo's hand while the base has over 200 magazines (rockets come after the guns)."""
import json, sys; sys.argv = ["x"]
exec(open("fsilo.py").read().split("a = S(\"flube\")")[0])
s = S("erf"); g = G("rocket-fuel", 200)
for x, y in ((121, 25), (122, 25), (122, 24), (122, 23)): s.e("pipe", x, y)
s.e("assembling-machine-2", 124, 23, "W recipe=rocket-fuel " + g)
s.e("fast-inserter", 126, 22, "E " + g); s.e("requester-chest", 127, 22, Q({"solid-fuel": 100}))
s.e("inserter", 126, 24, "W " + g); s.e("storage-chest", 127, 24)
p = s.e("medium-electric-pole", 126, 21); q = s.e("medium-electric-pole", 124, 27); s.w(p, q)
s.e("fast-inserter", 48, -16, "W use_filters=true filters=rocket-fuel " + G("firearm-magazine", 200, ">")); s.e("requester-chest", 47, -16, Q({"rocket-fuel": 100}))
a = s.e("medium-electric-pole", 47, -18); b = s.e("medium-electric-pole", 43, -16); s.w(a, b)
s.write()
