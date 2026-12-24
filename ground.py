"""Print the Fulgora ground in the design's cells: ~ sea or cliff, s scrap, o ruin."""
import sys, os; sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from fk.api import read_terrain
t = read_terrain(os.path.dirname(os.path.abspath(__file__)) + "/fulgora_ground.txt"); b = set(t.blocking()); r = {c for v in t.resources.values() for c in v}; k = {c for v in (t.rocks or {}).values() for c in v}
for y in range(56, 124): print("%4d " % y + "".join("~" if (x, y) in b else "s" if (x, y) in r else "o" if (x, y) in k else "." for x in range(-25, 50)))
