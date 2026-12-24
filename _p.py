from s21_fire import *
r=Run(log=False); S=ring_n(r); print("clash",clashes(S)[:5]); print(dict(S.bill())); print(sorted((k[1],k[2]) for k in S.e if k[0][:5]=="flame"))
no=power.taken(r,-75,-110,240,100); print([k for k in S.e if set(tiles(*k))&no][:8])
