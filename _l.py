from s17_order import *
r=Run(log=False); r.load("s17d"); S=stands(r); from collections import Counter; print(Counter((int(k[1])//10*10,int(k[2])//10*10) for k in S.e)); print(lit(r), r.ghosts(), r.clock())
