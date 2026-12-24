"""Every coal train with coal aboard is sent on to unload (it may have been waiting for a depot), those without to load.  coal.py [all]"""
from cluster import *; from g import *
def send(g): return g.lua("""local n,m=0,0 for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do if t.group=='coal' and #t.carriages==3 then local c=t.get_item_count('coal') local at=t.station and t.station.backer_name or '' local R=t.schedule.records local cur=R[t.schedule.current].station
 if c>=600 and cur~='U coal' then t.manual_mode=false for i,r in pairs(R) do if r.station=='U coal' then t.go_to_station(i) n=n+1 break end end end end end rcon.print('coal trains sent to unload '..n)""").strip()
if __name__=='__main__': print(send(main()))
