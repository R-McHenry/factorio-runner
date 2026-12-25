from s22_walls import *
r=Run(log=False); r.load("s22a"); S=ring_e(r); print(r.clock(), S.bill(), sorted(k[1:] for k in S.e if k[0][:5]=="flame"))
