"""The loading chests of a block's station become the robots' too: provide.py i,j SIDE K ..."""
from balance import *
g=main(); a=sys.argv[1:]
for q,s,k in zip(a[::3],a[1::3],a[2::3]):
    c=tuple(map(int,q.split(','))); z=sides(g,c,s,'coal'); print(q,s,k,order(g,z[int(k)][0],'passive-provider-chest'))
