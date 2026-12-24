from city import *
for c in sorted(PLAN): print(c, PLAN[c][0], stations(PLAN[c][1](*c)))
