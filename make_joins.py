"""The second iron and copper lanes give half of what they carry to the first ones, above the taps."""
from base import *
J = Lay("joins")
J.put("splitter", -46, -20, "S"); J.belt((-45, -19), (-44, -19))
J.put("splitter", -68, -20, "S"); J.belt((-68, -19), (-69, -19))
J.save()
print(cells_of("joins") & cells_of("steel", "line_copper", "rg", "smelt_c1", "smelt_i1", "smelt_c0", "smelt_i0", "circuits", "bus2", "bus1"))
