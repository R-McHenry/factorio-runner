"""Order one arm of the town's workshop to another product, live: vj.py SIDE ITEM N [ASK=N ...]. Prints the lines a plan would hold."""
import os, sys, subprocess, time
from make_silo import vjob
from make_metal import V5
side, item, n = sys.argv[1], sys.argv[2], int(sys.argv[3]); extra = {a.split("=")[0]: int(a.split("=")[1]) for a in sys.argv[4:]}
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
def fk(line):
    a = line.split(); a = [x.replace("out/", "challenge/out/") if x.startswith("out/") else x for x in a]
    print(line.strip()); print("  " + (subprocess.run([sys.executable, "-m", "fk", *a, "--sim", "--folder", ".game/replay"], cwd=root, capture_output=True, text=True).stdout.strip().splitlines() or ["-"])[-1][:150])
FULL = {}
for l in vjob(side, item, n, extra, base=V5, name="w", machine="assembling-machine-2") + ["  paste out/town_poles_b.fkp @0,0 ghosts on vulcanus"]:
    if l.strip().startswith("at "): time.sleep(2.5)
    else: fk(l)
