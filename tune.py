"""tune.py NAME PICKLE X0,Y0,X1,Y1 K piece,piece...: route fk/NAME.fk on the pickled site with some pieces shifted a little; says if it is complete"""
import sys, re, random, pickle, time; sys.path[:0] = ["challenge", "."]
from b import *
name, pk, box, k, names = sys.argv[1], sys.argv[2], tuple(map(int, sys.argv[3].split(","))), int(sys.argv[4]), sys.argv[5].split(",")
random.seed(k); s = Site(); s.cells, s.poles = pickle.load(open(pk, "rb"))
txt = open(f"challenge/fk/{name}.fk").read()
for n in names if k else []:
    txt = re.sub(rf"(?m)^({n} = .*@\()(-?\d+), (-?\d+)", lambda m: f"{m[1]}{int(m[2]) + random.choice([-1, 0, 1])}, {int(m[3]) + random.choice([-1, 0, 1])}", txt)
open(f"challenge/fk/{name}_t{k}.fk", "w").write(txt)
exec(open("challenge/tech.py").read())
district(s, f"{name}_t{k}", box, TECH, show=k == 0)
