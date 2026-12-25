from s22_walls import *
from run import Quads
r=Run(log=False); Q=Quads(r, YARD+[tuple(q) for q in json.load(open(QF))]); Q.set(2,"iron-gear-wheel",80); Q.set(3,"iron-gear-wheel",80)
