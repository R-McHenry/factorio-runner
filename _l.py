from s18_oil import *
r=Run(log=False); P=pipe(r); print(bill(P)); B=wires_out(r); print(bill(B)); no=power.taken(r,15,-15,215,260)
print([ (k[:3]) for S in (P,B) for k in S.e for c in tiles(*k) if c in no][:10], clashes(P))
print(g:=0, r.stock("pumpjack"), r.stock("pipe-to-ground"), r.stock("big-electric-pole"))
