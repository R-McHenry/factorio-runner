"""Stage 36: four roboports from the oil works to the steam plant, 48 tiles apart: the home network reaches the plant and the coal field,
so its robots mend and rearm there without the spidertron. The plant's belt and pipe had been cut four times."""
from s35_near_copper import *
ROAD = [(296, -34), (328, -80), (332, -127), (378, -175)]
def road():
    p = Plan("robot road")
    for x, y in ROAD: p.add("roboport", x, y); p.add("big-electric-pole", x+4, y+1)
    return p
