"""The second steel works' end: its feed ran on into the output, so coal filled the chests and 24 furnaces stood. One cell of the feed goes (-61,72), the end is laid afresh with
hands that take steel only, and a floor press stands on it (20 steel, 20 cables a piece)."""
from lib import *
S = dict(use_filters=True, filters=[{"index": 1, "name": "steel-plate", "quality": "normal", "comparator": "="}])
L = Lay("steelfix")
for x in range(-60, -51): L.put("transport-belt", x, 72, "E")
for x in (-58, -57): L.ins(x, 73, "N", kind="fast-inserter", **S)
L.put("assembling-machine-2", -58, 74, recipe="space-platform-foundation"); L.ins(-57, 77, "N", kind="fast-inserter"); L.put("passive-provider-chest", -57, 78)
L.put("assembling-machine-2", -54, 74, recipe="copper-cable"); L.ins(-55, 75, "E", kind="fast-inserter"); L.ask(-50, 75, {"copper-plate": 100}); L.ins(-51, 75, "E", kind="fast-inserter")
for x in (-54, -53): L.ins(x, 71, "S", kind="fast-inserter", **S); L.put("passive-provider-chest", x, 70)
L.save(pole="medium-electric-pole", stand=[("medium-electric-pole", -59, 73)], off={(x, y) for x in range(-90, -54) for y in range(58, 74)} | {(x, y) for x in range(-90, -59) for y in range(58, 90)})
# the freighter's floor was the narrow place: the two presses by the structure makers get steel by robot too (their belt has none left for them), the third a second ask for copper
L = Lay("pressfeed")
for x in (-32, -24): L.ask(x, 38, {"steel-plate": 200}); L.ins(x, 39, "N", kind="fast-inserter")
L.ask(-53, 78, {"copper-plate": 200}); L.ins(-53, 77, "S", kind="fast-inserter")
L.save()
# processing units: their belt ran short of circuits while nine hundred lay in store
L = Lay("pufeed")
for x in (-28, -22, -16): L.ins(x, 18, "E", kind="fast-inserter"); L.ask(x + 1, 18, {"electronic-circuit": 80, "advanced-circuit": 8})
L.save()
# structures: steel by robot to each maker, their belt carries too little
L = Lay("ldsfeed")
for x in (-30, -26, -22, -18, -10): L.ins(x, 50, "S", kind="fast-inserter"); L.ask(x, 51, {"steel-plate": 40})
for x in (-20, -14, -12): L.ins(x, 39, "N", kind="fast-inserter"); L.ask(x, 38, {"steel-plate": 40})
L.save()
