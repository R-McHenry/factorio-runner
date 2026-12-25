"""Lets the game go on and looks after studies and mines. 99_on.py GAME [hours]"""
import os, sys; os.environ["KEEP"] = "1"; sys.path[:0] = ["challenge/lib", "challenge"]
from fac import *
if __name__ == "__main__":
    g = Game(sys.argv[1]); t = g.tick()
    while (g.tick()-t)/216000 < float(sys.argv[2] if len(sys.argv) > 2 else 1000): g.run(120)
