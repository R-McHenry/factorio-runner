"""Every wagon locked to its train's item, slot by slot, as by hand in its window: no loading hand can put anything else in."""
from g import *
def lock(g): return g.lua("""local n,bad=0,'' for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do if #t.carriages==3 and t.group and t.group~='' then local it={} for q in (t.group=='coal2' and 'coal' or t.group):gmatch('[^+]+') do it[#it+1]=q end if #it==1 then it[2]=it[1] end
 local W=t.cargo_wagons if t.front_stock.type~='locomotive' then W={W[2],W[1]} end for k,w in pairs(W) do local v=w.get_inventory(defines.inventory.cargo_wagon) if prototypes.item[it[k]] and v.supports_filters() and not v.is_filtered() then local c=v.get_contents() local ok=true for _,x in pairs(c) do if x.name~=it[k] then ok=false bad=bad..t.group..':'..x.name..'='..x.count..' ' end end
 if ok then for i=1,#v do v.set_filter(i,it[k]) end n=n+1 end end end end end rcon.print('locked '..n..' wagons '..bad)""").strip()
if __name__=='__main__': print(lock(main()))
