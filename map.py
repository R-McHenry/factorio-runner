"""the island as it will stand: '#' taken, '.' free, '~' oil; from ground.txt and every out/s*.fkp"""
import glob,sys
from lib import *
from make_s9 import G
def taken():
    t={}
    for l in open('occupied.txt'):
        p=l.split(); t[int(p[0]),int(p[1])]=p[2]
    for f in sorted(glob.glob('out/s*.fkp')):
        L=Lay('_x')
        for l in open(f):
            if l.startswith('e '):
                p=l.split(); x,y=map(int,p[3].split(',')); d=p[4] if len(p)>4 and p[4] in 'NESW' else 'N'
                try: 
                    for c in L.cells(p[2],x,y,d): t[c]=p[2]
                except Exception as e: pass
    return t
if __name__=='__main__':
    T=taken(); B=set(G.blocking())|set(G.cliffs)
    print('      '+''.join(str(abs(x)//10) if x%10==0 else ' ' for x in range(-78,-16)))
    for y in range(-136,-62): print('%5d '%y+''.join('~' if (x,y) in B else 'P' if T.get((x,y))==POLE else '#' if (x,y) in T else '.' for x in range(-78,-16)))
