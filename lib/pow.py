"""power: what each kind of generator gives and what is asked, MW over the last minute; how full the ports are"""
from g import *
def power(g): return g.lua("""local s=game.surfaces.nauvis local o={} local seen={} for _,p in pairs(s.find_entities_filtered{type='electric-pole',force='player'}) do local id=p.electric_network_id if id and not seen[id] then seen[id]=true local st=p.electric_network_statistics local t='net '..id..':'
 for _,c in ipairs{'output','input'} do local sum=0 local by={} for n in pairs(st[c..'_counts']) do local v=st.get_flow_count{name=n,category=c,precision_index=defines.flow_precision_index.one_minute,count=false}*60/1e6 if v>.2 then by[#by+1]={n,v} end sum=sum+v end table.sort(by,function(a,b) return a[2]>b[2] end) t=t..(c=='output' and ' GIVES ' or ' TAKES ')..string.format('%.1f',sum) for i=1,math.min(6,#by) do t=t..' '..by[i][1]..string.format('=%.1f',by[i][2]) end end o[#o+1]=t end end
 local low=0 for _,r in pairs(s.find_entities_filtered{name='roboport',force='player'}) do if r.energy<3e7 then low=low+1 end end rcon.print(table.concat(o,'\\n')..'\\nports low '..low)""").strip()
if __name__=='__main__': print(power(main()))
