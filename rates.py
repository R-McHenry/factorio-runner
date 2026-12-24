"""rates.py: machine counts for a set of targets. usage: rates.py item=permin ..."""
import json,sys,math,os
from collections import defaultdict
H=os.path.dirname(os.path.abspath(__file__))
R={r['name']:r for r in json.load(open(H+'/pack/catalog.json'))['recipes']}
SRC={'petroleum-gas','light-oil','heavy-oil','water','crude-oil','iron-ore','copper-ore','stone','coal'}
SP=lambda r:{'smelting':1,'chemistry':1,'rocket-building':1,'oil-processing':1}.get(r['category'],.75)
def solve(t):
    need=defaultdict(float); mach=defaultdict(float)
    def go(i,q):
        need[i]+=q
        if i in SRC: return
        r=R[i]; k=[p['amount'] for p in r['products'] if p['name']==i][0]
        c=q/k; mach[i]+=c*r['energy']/SP(r)
        for g in r['ingredients']: go(g['name'],c*g['amount'])
    for i,q in t.items(): go(i,q/60)
    return need,mach
if __name__=='__main__':
    n,m=solve({a.split('=')[0]:float(a.split('=')[1]) for a in sys.argv[1:]})
    for i in sorted(n,key=lambda i:-n[i]): print(f"{i:26}{n[i]:9.3f}/s {m.get(i,0):7.1f}")
