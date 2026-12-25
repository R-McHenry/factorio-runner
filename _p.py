from s21_fire import *
r=Run(log=False); S,ps,c=mine_h(r); print(S.bill(), c); print(ps[-1], S.wires[-1:])
import sys
if len(sys.argv)>1: 
    r.lay(S,"the second home row")
