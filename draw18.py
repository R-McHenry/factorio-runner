"""draw18.py: the silo again, inside the wall this time."""
from draw17 import *
import sys
R = [(e[1] + 0, e[2]) for l in W.layers.values() for e in l.e.values() if e[0] == "roboport"]
def spots(w, h, x0, y0, x1, y1):
    return [(x, y) for y in range(y0, y1) for x in range(x0, x1) if all((a, b) not in W.occ and (a, b) not in HARD for a in range(x, x + w) for b in range(y, y + h))]
if __name__ == "__main__" and "spots" in sys.argv:
    print(spots(13, 15, 130, 0, 262, 130)[::15]); print(R)

for l in ("silo", "orbit"):                 # the first silo stood outside the wall and fell at 16h45
    pass
s2_ = W.layer("silo2"); SX, SY = 247, 86
s2_.put("rocket-silo", SX, SY, recipe="rocket-part", launch_to_orbit_automatically=True)
for dx in (-3, 0, 3):
    s2_.put("fast-inserter", SX + dx, SY - 5, "N"); s2_.put("requester-chest", SX + dx, SY - 6, **want(processing_unit=60, low_density_structure=60, rocket_fuel=60))
s2_.put("fast-inserter", SX + 1, SY - 5, "N"); s2_.put("requester-chest", SX + 1, SY - 6, **want(satellite=1))
s2_.cover(MP); s2_.write()
sb = W.layer("padbench")               # the first one's asking chest stood a tile outside every port's reach
bench(sb, 254, 24, "cargo-landing-pad", 1, dict(concrete=200, steel_plate=25, processing_unit=10), bar=1)
sb.cover(MP); sb.write()
em = W.layer("enginetap")               # blue science's engines stand full on their belt; the one maker of electric engines waited for engines
for y in (104, 106): em.put("fast-inserter", 138, y, "W", **below("engine-unit", 200)); em.put("passive-provider-chest", 139, y)
em.put("fast-inserter", 208, 77, "W"); em.put("requester-chest", 207, 77, **want(engine_unit=60))
em.cover(MP); em.write()
pf = Layer(W, "pufast")                 # one long hand gave each processing-unit maker 72 circuits a minute, 3.6 units' worth; the belt's end lies next to them
for x in (204, 211, 218, 225): pf.put("fast-inserter", x, 49, W.occ[(x, 49)][3], force=True)
pf.write()
g10 = W.layer("gunsw")                  # batteries ran short: guns with rounds by robot hold the western port meanwhile
guns_at(g10, [(-392, 176, 5), (-374, 176, 4), (-368, 188, 4), (-396, 190, 4), (-412, 176, 4), (-426, 188, 4)], kind="gun-turret"); g10.write()
ac = W.layer("acidhands")               # one long hand of sulfur held all acid, so all batteries, at 14 crafts a minute
W.occ.pop((192, 96), None)
for y in (96, 97): ac.put("transport-belt", 192, y, "S", force=True)
ac.put("long-handed-inserter", 190, 97, "E"); ac.cover(MP); ac.write()
l3 = W.layer("lasermake")              # two makers gave four lasers a minute
LM = []
for x, y in spots(3, 6, 139, 100, 190, 176):
    if len(LM) < 3 and abs(x + 1 - 166) < 24 and all(abs(x + 1 - a) > 3 or abs(y + 1 - b) > 6 for a, b in LM): LM.append((x + 1, y + 1))
print("laser makers", LM)
for x, y in LM: bench(l3, x, y, "laser-turret", 100, dict(steel_plate=60, battery=36, electronic_circuit=60), bar=5)
l3.cover(MP); l3.write()
nf = W.layer("lasers11")                # the raids on the western copper come from the north, over (-384,140)
guns_at(nf, [(-392, 166, 9), (-376, 166, 9), (-366, 176, 6), (-406, 170, 6)]); nf.cover(MP); nf.write()
wa = Layer(W, "westall")                # all that stands in the west but the poles (a pasted pole loses wires): laid again when a raid has passed
for l in list(W.layers.values()):
    for k, (n, x, y, d, a) in list(l.e.items()):
        if x < -330 and "pole" not in n and any(W.occ.get(c, [0] * 5)[4] == l.name for c in foot(n, x, y, d)): wa.e[k] = (n, x, y, d, a)
wa.write()
c1 = W.layer("creep1")                  # nine spawners stand 40 tiles east of the western copper: lasers within reach of the first four
guns_at(c1, [(-353, 194, 9)]); c1.cover(MP); c1.write()
for y in (98,):                         # a third hand of sulfur
    ac.put("transport-belt", 192, y, "S"); ac.put("long-handed-inserter", 190, y, "E")
ac.cover(MP); ac.write()
hr = W.layer("lasers12")                # home's own ring: a raid went through the arrays at 17h55
guns_at(hr, [(-40, 2, 4), (-36, 66, 4), (-50, 84, 4), (-6, 72, 4), (-46, -20, 3), (30, -42, 3), (100, -26, 3)]); hr.cover(MP); hr.write()
r5 = Layer(W, "row54")
for (x, y), v in list(W.occ.items()):
    if y == 54 and -25 <= x <= 24 and v[0] == "transport-belt": r5.put("transport-belt", x, y, v[3], force=True)
r5.write(); g5 = Layer(W, "gate55"); g5.put("transport-belt", -25, 55, "N", force=True); g5.put("transport-belt", -25, 53, "S", force=True); g5.write()
ei = W.layer("ironshelf")               # plates for the robots off the eastern row, which stood full while the battery makers waited
for y in (-2, 0): ei.put("fast-inserter", 170, y, "W", **below("iron-plate", 1500)); ei.put("passive-provider-chest", 171, y)
ei.cover(MP); ei.write()
b3 = W.layer("bat3")                    # three more battery plants on the same acid
for x in range(211, 227): b3.put("pipe", x, 102)
for x in (218, 222, 226): bench(b3, x, 104, "battery", 2000, dict(iron_plate=60, copper_plate=60), m="chemical-plant", bar=11)
b3.cover(MP); b3.write()
br = W.layer("bricks")                  # one stone furnace made all brick: walls, so military packs, so weapon research waited
BR = []
for x, y in spots(3, 6, 139, 86, 188, 130):
    if len(BR) < 3 and all(abs(x - a) > 3 or abs(y - b) > 6 for a, b in BR): BR.append((x, y))
print("bricks", BR)
for x, y in BR:
    br.put("stone-furnace", x + 1, y + 1); br.put("fast-inserter", x, y + 2, "S"); br.put("requester-chest", x, y + 3, **want(stone=100, coal=10))
    br.put("fast-inserter", x + 1, y + 2, "N", **below("stone-brick", 1000)); br.put("passive-provider-chest", x + 1, y + 3)
br.cover(MP); br.write()
c3 = W.layer("cable3")                  # a third cable maker for the eastern red circuits: the last five of twelve stood for want of it
for x in (196, 197, 198): c3.put("transport-belt", x, 8, "E")
c3.put("transport-belt", 199, 8, "N"); c3.put("transport-belt", 199, 7, "N")
c3.put("fast-inserter", 200, 7, "W"); c3.put("assembling-machine-2", 202, 7, recipe="copper-cable"); c3.put("fast-inserter", 202, 5, "S")
c3.cover(MP); c3.write()
sh2 = W.layer("sulfurhands")            # and the sulfur plant's one hand out gave 138 a minute, for acid and blue packs both
for y in (97, 98): sh2.put("fast-inserter", 193, y, "E")
sh2.cover(MP); sh2.write()
def region(name, x0, y0, x1, y1):       # what stands in a box in the end, but the poles: to lay again after a raid
    l = Layer(W, name)
    for q in list(W.layers.values()):
        for k, (n, x, y, d, a) in list(q.e.items()):
            if x0 <= x <= x1 and y0 <= y <= y1 and "pole" not in n and n != "substation" and any(W.occ.get(c, [0] * 5)[4] == q.name for c in foot(n, x, y, d)): l.e[k] = (n, x, y, d, a)
    l.write()
n13 = W.layer("lasers13")               # the raid of 19h15 came from the north, right into the mall
guns_at(n13, [(58, -36, 4), (76, -36, 4), (94, -36, 4), (112, -36, 4), (130, -36, 4)]); n13.cover(MP); n13.write()
s14 = W.layer("lasers14")               # and another from the south into the solar field
guns_at(s14, [(100, 342, 4), (122, 342, 4), (148, 342, 4), (170, 300, 4), (24, 262, 4), (26, 296, 4)]); s14.cover(MP); s14.write()
sl_ = Layer(W, "steelhands")
for (x, y), v in list(W.occ.items()):
    if y == 43 and 63 <= x <= 80 and "inserter" in v[0]: sl_.put("fast-inserter", x, y, v[3], force=True)
sl_.write()
region("westroad", -329, 60, -62, 110); region("mallnorth", 60, -42, 172, 3); region("sunall", 24, 190, 175, 350); region("steamall", -40, 62, 70, 140)
region("oilfield", 110, 145, 220, 256); region("neast", 172, -90, 330, -10); region("midsouth", 60, 60, 172, 190)
es = W.layer("steelshelf")              # the eastern steel lay on its belt while the laser makers' robots found none in the west
for y in (-2, 0, 2): es.put("fast-inserter", 165, y, "E", **below("steel-plate", 1500)); es.put("passive-provider-chest", 164, y)
es.cover(MP); es.write()
sa = Layer(W, "satask")                 # the satellite bench's asking chest: laid when a satellite is wanted, ordered out when it is made
for k, (n, x, y, d, a) in W.layers["silobench"].e.items():
    if n == "requester-chest" and (x, y) == (287, 41): sa.put(n, x, y, d, force=True, **a)
sa.write()
ls = Layer(W, "ldssteel")               # steel for the structure makers by robot: the shelves had it all and the belt none
for x in (196, 197):
    ls.put("fast-inserter", x, 61, "S"); ls.put("requester-chest", x, 62, **want(steel_plate=200))
ls.write()
cf = Layer(W, "copperfly")             # copper for the eastern cable makers by robot: the west's plates backed up while eight makers in the east starved
for x in (193, 194, 195, 200):
    cf.put("fast-inserter", x, -14, "N"); cf.put("requester-chest", x, -15, **want(copper_plate=400))
for x in (112, 113, 114):
    cf.put("fast-inserter", x, 26, "N"); cf.put("passive-provider-chest", x, 27)
cf.put("medium-electric-pole", 113, 28); cf.write()
fu = Layer(W, "fuel2")                 # six more rocket fuel makers and four solid fuel ones, by robot: 860 a rocket, and four makers gave eight a minute
for y in (132, 131): fu.put("pipe", 229, y)
for x in range(229, 264): fu.put("pipe", x, 130)
for cx in range(232, 263, 6):
    fu.put("assembling-machine-2", cx, 128, "S", recipe="rocket-fuel")
    fu.put("requester-chest", cx + 3, 127, **want(solid_fuel=100)); fu.put("fast-inserter", cx + 2, 127, "E")
    fu.put("fast-inserter", cx + 2, 129, "W", **below("rocket-fuel", 300)); fu.put("passive-provider-chest", cx + 3, 129)
    fu.put("medium-electric-pole", cx + 3, 128)
for cx in range(236, 255, 6):
    fu.put("chemical-plant", cx, 132, recipe="solid-fuel-from-light-oil")
    fu.put("fast-inserter", cx + 2, 131, "W", **below("solid-fuel", 1000)); fu.put("passive-provider-chest", cx + 3, 131)
fu.put("medium-electric-pole", 229, 127); fu.write()
pc = Layer(W, "plasticcoal")           # coal for plastic by robot when the boilers take the belt's
for y in (97, 98): pc.put("fast-inserter", 206, y, "E"); pc.put("requester-chest", 207, y, **want(coal=200))
pc.put("medium-electric-pole", 206, 99); pc.write()
sf = Layer(W, "steamfuel")             # surplus solid fuel burns under the boilers: at night they had no coal, and plastic none either
for y in (84, 85, 87): sf.put("fast-inserter", 64, y, "E"); sf.put("requester-chest", 65, y, **want(solid_fuel=150))
sf.put("medium-electric-pole", 59, 90); sf.put("medium-electric-pole", 65, 86); sf.write()
cc = Layer(W, "coalcross")             # the southern coal row ran dry at 21h40 and with it every furnace and plastic plant in the east: hands from the northern row onto the southern belt
for x in range(36, 56):                 # the drills drawn here are spent and gone
    for y in range(51, 57): W.occ.pop((x, y), None)
for x in (43, 44, 45): cc.put("fast-inserter", x, 51, "N")
cc.path([(45, 52), (42, 52), (42, 56)]); cc.put("transport-belt", 42, 56, "S", force=True)
cc.put("fast-inserter", 38, 51, "N", **below("coal", 600)); cc.put("passive-provider-chest", 38, 52); cc.write()
wf = Layer(W, "westfuel")              # and solid fuel into the western coal line, whose coal goes east now
for x in (39, 40, 41): wf.put("fast-inserter", x, 51, "S"); wf.put("requester-chest", x, 52, **want(solid_fuel=150))
wf.write()
et = Layer(W, "eastcoal")              # the new field's coal by robot into the eastern trunk's coal lane, below its first splitter
for y in (-24, -25, -27): et.put("fast-inserter", 239, y, "W"); et.put("requester-chest", 238, y, **want(coal=300))
et.put("medium-electric-pole", 241, -27); et.put("medium-electric-pole", 238, -26); et.write()
pg = Layer(W, "pucircuits")            # circuits for the processors by robot, onto the empty lane of their belt
for x in (208, 209, 210, 211): pg.put("fast-inserter", x, 45, "N"); pg.put("requester-chest", x, 44, **want(electronic_circuit=400))
pg.write()
