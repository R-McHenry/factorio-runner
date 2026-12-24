"""s8: a five scrap recyclers with two hands each; b green and red science on assembling machines 2; slot files."""
from lib import *
from make_s1 import slot
a = Lay("s8a_scrap"); a.tl(REC, -68, -87, "E")
# the gate: scrap comes in only while the ring holds fewer than 550 pieces (one lane holds 690), or it fills up and stands still for ever
a.add(BELT, -64, -91, "N", key="tap", circuit_read_hand_contents="true", circuit_contents_read_mode=2); a.add("arithmetic-combinator", -71, -90, "N", key="sum", arithmetic_conditions=SUM)
for y in (-91, -90, -89, -87, -86): k = a.ins(-69, y, "W", FAST, **when("signal-T", 550))
for y in (-92, -93, -95): k = a.ins(-69, y, "W", FAST, **when("signal-T", 550))
for y in (-88, -86, -84, -82, -80): a.ins(-59, y, "E", FAST)
a.write()
b = Lay("s8b_am2")
for i, r in enumerate(["transport-belt", "logistic-science-pack", "inserter", "logistic-science-pack", "transport-belt", "logistic-science-pack", "inserter"]):
    if "science" in r: b.add(A2, -60 + 4 * i, -93, recipe=r)
for x in (-52, -48, -44, -40): b.add(A2, x, -82, recipe="automation-science-pack")
for x, r in ((-52, "engine-unit"), (-48, "chemical-science-pack"), (-42, "chemical-science-pack"), (-38, "engine-unit")): b.add(A2, x, -76, recipe=r)
b.write()
s = Lay("_slot_am2"); slot(s, -56, recipe=A2, stock=30, assembling_machine_1=10); s.write()
s = Lay("_slot_arith"); slot(s, -48, recipe="arithmetic-combinator", stock=3, out=PASS, copper_cable=20); s.write()
