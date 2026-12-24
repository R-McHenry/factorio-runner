import sys; sys.path.insert(0,'..')
from s18_oil import *
import pickle
r=Run(log=False); no=power.taken(r,-20,-40,215,255); pickle.dump(no,open("/tmp/no.pkl","wb")); best=[]
for x0 in (62,64,66,74,76):
  for y in range(56,64):
    for x in (184,186,196,198,200,202,204):
        S=Sheet2(); pts=[(18,-12),(18,-3),(x0,-3),(x0,y),(x,y),(x,223)]+([(186,223)] if x!=186 else [])
        if any(p in no for p in pts): continue
        try: power.deep(S,no,*pts); best.append((sum(S.bill().values()),pts))
        except SystemExit as e: pass
best.sort(key=lambda b:b[0]); print(len(best),best[:4])
