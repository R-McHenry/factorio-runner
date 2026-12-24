"""Cells that two layout files both want, unless it is the same piece. clash.py A B"""
import sys, os
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from sushi import *
def rd(f):
    o = {}
    for l in open(f"{OUT}/{f}.fkp"):
        w = l.split()
        if w[:1] == ["e"]:
            x, y = map(int, w[3].split(",")); d = w[4] if len(w) > 4 and w[4] in "NESW" else "N"
            for c in cells_of(w[2], x, y, d): o[c] = (w[2], x, y)
    return o
a, b = rd(sys.argv[1]), rd(sys.argv[2]); print(sys.argv[1:], "clash:", sorted({(a[c], b[c]) for c in a if c in b and a[c] != b[c]})[:12])
