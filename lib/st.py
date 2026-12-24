"""every station: for each stop its block:trains bound for it/limit and whether it is open;  then trains per line"""
from g import *
g = main()
print(g.lua("""local T={} for _,s in pairs(game.train_manager.get_train_stops{}) do local n=s.backer_name if n~='Depot' then T[n]=(T[n] or '')..' '..math.floor((s.position.x-137)/96)..','..math.floor((s.position.y+95)/96)..':'..s.trains_count..'/'..s.trains_limit..(s.get_control_behavior() and s.get_control_behavior().disabled and ' shut' or '') end end
local G={} for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do local n=t.group or '' G[n]=(G[n] or 0)+1 end
local o={} for k,v in pairs(T) do o[#o+1]=k..' ='..v end for k,v in pairs(G) do o[#o+1]='~ '..v..' trains '..k end table.sort(o) rcon.print(table.concat(o,'\\n'))"""))
