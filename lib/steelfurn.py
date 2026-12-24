"""Stone furnaces of the city's smelters marked for steel ones (twice the plates for the same coal), as many as robots hold or the workshops can make.  steelfurn.py N"""
from cluster import *; from g import *; import sys
g=main(); n=int(sys.argv[1])
print(g.lua(f"""local s=game.surfaces.nauvis local n,m=0,0 for _,e in pairs(s.find_entities_filtered{{name='stone-furnace',area={{{{137,-95}},{{617,385}}}}}}) do if e.to_be_upgraded() then m=m+1 end end
for _,e in pairs(s.find_entities_filtered{{name='stone-furnace',area={{{{137,-95}},{{617,385}}}}}}) do if m>={n} then break end if not e.to_be_upgraded() and e.status==defines.entity_status.working then if e.order_upgrade{{target='steel-furnace',force='player'}} then m=m+1 n=n+1 end end end
rcon.print('to steel: '..n..' newly marked, '..m..' in all; steel ones stand '..s.count_entities_filtered{{name='steel-furnace'}})"""))
