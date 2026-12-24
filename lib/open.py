"""Some of a block's loading chests become the robots' (provider chests): open.py i,j N ...  They still load trains."""
from cluster import *; from g import *; import sys
from grid import vx,hy
g=main(); a=sys.argv[1:]
for q,n in zip(a[::2],a[1::2]):
    i,j=map(int,q.split(','))
    print(q,g.lua("""local s=game.surfaces.nauvis local n=0 for _,e in pairs(s.find_entities_filtered{name='iron-chest',area={{%d,%d},{%d,%d}}}) do if n<%s and e.position.x%%2>1 and e.order_upgrade{target='passive-provider-chest',force='player'} then n=n+1 end end rcon.print(n)"""%(vx(i),hy(j+1)-12,vx(i+1),hy(j+1)-3,n)))
