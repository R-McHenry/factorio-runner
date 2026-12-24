"""sulfur3.py: the two sulfur chests of sulfur2b lay out of every roboport's reach: a port beside them."""
from sulfur2 import *
def sulfur3(w):
    with w.stage("sulfur3"): w.put("roboport", 100, -2); w.pole(97, 0, "main")
    return w
def all_sulfur3(): return sulfur3(sulfur2(eastguard(morecoal(solid(shops(plastic4(stand())))))))
if __name__ == "__main__": w = all_sulfur3(); w.write(only=["sulfur3"])
