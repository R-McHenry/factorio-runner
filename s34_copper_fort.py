"""Stage 34: lasers round the far copper mine, razed at minutes ~2162 and ~2280, and the nests south of it."""
from s33_cracking import *
CU = (-470, 150, -290, 260)
CL = [(-430, 209), (-416, 209), (-402, 209), (-448, 214), (-448, 224), (-434, 229), (-420, 235), (-404, 229), (-390, 211), (-390, 228)]
def fort():
    p = laser_posts(CL, "copper lasers"); p.place()
    q = Plan("feeders"); poles(q, [(-440, 216), (-440, 224), (-432, 211), (-396, 211), (-396, 227), (-412, 230), (-426, 230)]); q.place(); return count(p)
