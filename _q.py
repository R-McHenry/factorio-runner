from s21_fire import *
r=Run(log=False); no=power.taken(r,-5,-50,75,62); from run import Sheet2
import io, contextlib
def ok(*p):
    try: power.deep(Sheet2(),no,*p); return True
    except SystemExit: return False
for a,b in (((27,-25),(36,-25)),((27,-26),(36,-26)),((27,-24),(36,-24)),((27,-27),(36,-27))): print(a, a in no, ok(a,b))
for x in range(35,50): 
    for y in (-25,-26,-24): 
        if ok((x,y),(x,28)) : print("col",x,y, ok((x,28),(29,28)), [t for t in (-24,-25,-26,-27) if ok((27,t),(x,t))])
