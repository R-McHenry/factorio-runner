"""An empty coal train that holds the steam plant's stop while every depot is taken is taken up by robots."""
from cluster import *; from g import *
def free(g): return g.lua("local o='' for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do if t.group=='coal' and t.get_item_count()==0 and #t.carriages==3 then local p=t.front_stock.position if math.abs(p.x-186)<6 and math.abs(p.y+91)<4 and t.state==defines.train_state.destination_full then for _,e in pairs(t.carriages) do e.order_deconstruction('player') end o='steam stop: an empty train taken up' end end end rcon.print(o)").strip()
if __name__=='__main__': print(free(main()))
