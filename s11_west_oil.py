"""Stage 11: the west works. More depots; the southern oil field's crude goes by tank train to a second oil works in the west, by the lake."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_home import *
DEPOTS_W = [(-81, "n"), (-113, "n"), (-145, "n"), (-177, "n")]
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
