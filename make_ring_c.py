"""The ring as it was mended in play: a fourth eater where steel and circuits were taken off, circuits and iron plate at other hands. Writes out/ring_c.fkp."""
from make_isle2 import *
q = Draw("rc_"); q.put("r", "recycler", -54, Y0 + 5, "N"); q.put("r", "transport-belt", -55, Y0 + 2, "N"); q.put("r", "inserter", -54, Y0 + 2, "N"); q.put("r", "recycler", -53, Y0 - 3, "S", "recipe=scrap-recycling")
q.put("r", "inserter", -56, Y0 + 2, "N", only_("electronic-circuit")); q.put("r", "inserter", -51, Y0 + 2, "N", only_("iron-plate")); q.put("r", "passive-provider-chest", -51, Y0 + 3)
if __name__ == "__main__": save(q.layout(), "ring_c")
