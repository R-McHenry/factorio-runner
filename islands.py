"""Pole islands of layout files pasted one over another: islands.py A [B ...]"""
import sys
top = {}
def r(k):
    while top[k] != k: k = top[k]
    return k
L = [l.split() for f in sys.argv[1:] for l in open(f"out/{f}.fkp")]
pos = {}
for w in L:
    if w[0] == "e" and "electric-pole" in w[2]: pos[w[1]] = w[3]; top[w[3]] = w[3]
for w in L:
    if w[0] == "w" and w[2] == "copper" and w[3] in pos and w[4] in pos: top[r(pos[w[3]])] = r(pos[w[4]])
import collections
c = collections.Counter(r(p) for p in top); print(sys.argv[1:], c.most_common(5))
