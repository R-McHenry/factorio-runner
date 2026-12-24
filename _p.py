from s17_order import *
r=Run(log=False); S=power.solid(r); no=power.taken(r,-5,-50,60,60)
from collections import Counter
print("on taken", [k for k in S.e if set(tiles(*k))&no]); print(clashes(S)); print([k for k in S.e if k[0].startswith("pipe")]); print(S.bill()); print({k:r.stock(k) for k in S.bill()})
