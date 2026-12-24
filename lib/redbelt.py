"""The yellow belts of a block marked for red ones (one lane of ore on yellow feeds only half a row of steel furnaces).  redbelt.py i,j ..."""
from g import *; import sys
g=main()
for a in sys.argv[1:]:
    i,j=map(int,a.split(','))
    print(a,g.lua("""local s=game.surfaces.nauvis local n=0 for a,b in pairs{['transport-belt']='fast-transport-belt',['underground-belt']='fast-underground-belt',splitter='fast-splitter'} do for _,e in pairs(s.find_entities_filtered{name=a,area={{%d,%d},{%d,%d}}}) do if not e.to_be_upgraded() and e.order_upgrade{target=b,force='player'} then n=n+1 end end end rcon.print(n)"""%(137+i*96+3,-95+j*96+3,137+i*96+93,-95+j*96+93)).strip())
