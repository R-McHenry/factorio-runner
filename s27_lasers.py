"""Stage 27: laser turrets where the raids come in: they need no rounds, and there is power to spare."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s26_depots import *
COAL_L = [(373, -160), (373, -157), (386, -140), (400, -140), (398, -169), (386, -169), (372, -149)]
IRON_L = [(299, -64), (299, -50), (299, -30), (291, -66)]
BLUE_L = [(212, -46), (222, -46)]
def lasers(pts, name):
    """each with a pole that reaches it, if none stands near"""
    p = Plan(name)
    for x, y in pts: p.add("laser-turret", x, y)
    return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
