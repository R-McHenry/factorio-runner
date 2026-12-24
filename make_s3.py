"""s3: the scrap line: a the belt and the first five drills, b the other nine."""
from lib import *
DR = "electric-mining-drill"
a = Lay("s3a_drills")
a.belt((-41, -107), (-70, -107), (-70, -96))
for x, y in [(-45, -105), (-45, -109), (-49, -109), (-49, -105), (-42, -105)]: a.add(DR, x, y, "S" if y == -109 else "N")
a.pole((-51, -111), (-39, -103)); a.write()
b = Lay("s3b_drills"); b.belt((-33, -107), (-42, -107))
for x, y in [(-42, -109), (-39, -105), (-39, -109), (-36, -105), (-36, -109), (-33, -105), (-33, -109), (-52, -105), (-52, -109)]: b.add(DR, x, y, "S" if y == -109 else "N")
b.pole((-42, -111), (-36, -111), (-34, -103)); b.write()
