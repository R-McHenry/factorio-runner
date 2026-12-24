from grow import *
d, lay, j = main("s01", 1, fresh=True)
without(lay, "s01a", ["rp_iron", "rp_cu", "rp_coal"])
split(lay, "s01b", ["rp_iron", "rp_cu", "rp_coal"])
split(lay, "b3", ["b3"])      # the bench again after its hand was taken out: a hand that holds the last trade's item never lets go
