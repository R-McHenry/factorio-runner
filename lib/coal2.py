"""Coal trains sent over to the second platform (group coal2: Fuel -> U coal): coal2.py N"""
from g import *; import sys
g=main()
print(g.lua("""local n=0 local m for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do if t.group=='coal2' then m=t end end if not m then rcon.print('no coal2 train yet') return end
for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do if n<%d and t.group=='coal' and t.state==defines.train_state.wait_station and t.get_item_count('coal')==0 then t.group='coal2' n=n+1 end end rcon.print('moved '..n)"""%int(sys.argv[1])))
