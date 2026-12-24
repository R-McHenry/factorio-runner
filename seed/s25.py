"""Workshop hands made fast, steel held at 3,000, one more red-circuit machine, and the mall (lib/mall.py) takes over the workshops."""
from cluster import *; from g import *
g=main()
print(g.lua("""local s=game.surfaces.nauvis local n=0 for _,e in pairs(s.find_entities_filtered{name='inserter',force='player',area={{-18,20},{24,56}}}) do if e.order_upgrade{target='fast-inserter',force='player'} then n=n+1 end end rcon.print('hands '..n)
local k=0 for _,c in pairs(s.find_entities_filtered{type='logistic-container',force='player'}) do if c.get_inventory(1).get_item_count('steel-plate')>200 then for _,h in pairs(s.find_entities_filtered{type='inserter',position=c.position,radius=2}) do if h.drop_target==c then local b=h.get_or_create_control_behavior() b.connect_to_logistic_network=true b.logistic_condition={first_signal={type='item',name='steel-plate'},comparator='<',constant=3000} k=k+1 end end end end rcon.print('steel hands '..k)"""))
