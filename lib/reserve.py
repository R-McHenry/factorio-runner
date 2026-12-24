"""the cells the city's drawing needs (streets, stations, blocks), so that no pole, turret or port is put there: reserved.json, read by stands()"""
from city import *
C=[(i,j) for i in range(BOX[0]+1) for j in range(BOX[1]+1)]
Y,B=make(C, box_segs(0,0,*BOX)); R={c for c,v in Y.out().occ.items() if 'pole' not in str(v)}
for c,b in B.items(): R|={k for k,v in b.L.occ.items() if v!='roboport' and 'pole' not in str(v)}
json.dump(sorted(R),open('challenge/reserved.json','w'),separators=(',',':')); print(len(R))
