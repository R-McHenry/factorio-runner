from s21_fire import *
r=Run(log=False); S=ring_m(r); print(clashes(S), S.bill(), sorted(k[1:] for k in S.e if k[0][:5]=="flame"))
