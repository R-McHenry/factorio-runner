"""python wait.py TECH|hours LIMIT_MINUTES : time moves, the research list kept full, until TECH is known"""
from cluster import *; from g import *; import sys
g = main(); t, lim = sys.argv[1], float(sys.argv[2])
def c(): queue(g); return known(g, t) if t != '-' else False
until(g, c, lim, 4); print(stock(g))
