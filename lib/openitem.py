"""Chests of a block that hold an item become the robots' (provider chests; belts and trains still use them): openitem.py i,j ITEM N ..."""
from cluster import *; from g import *; import sys
from grid import vx,hy
g=main(); a=sys.argv[1:]
for q,it,n in zip(a[::3],a[1::3],a[2::3]):
    i,j=map(int,q.split(','))
    print(q,it,g.lua("""local s=game.surfaces.nauvis local n=0 for _,e in pairs(s.find_entities_filtered{name='iron-chest',area={{%d,%d},{%d,%d}}}) do if n<%s and e.get_inventory(1).get_item_count('%s')>500 and not e.to_be_upgraded() and e.order_upgrade{target='passive-provider-chest',force='player'} then n=n+1 end end rcon.print(n)"""%(vx(i),hy(j),vx(i+1),hy(j+1),n,it)).strip())
