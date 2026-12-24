"""What the construction robots are at: their orders by kind, what they carry, how far they still go."""
from cluster import *; from g import *
g=main()
print(g.lua("""local s=game.surfaces.nauvis local T,C,D={},{},{} local n,far=0,0 local N={} for k,v in pairs(defines.robot_order_type) do N[v]=k end
for _,r in pairs(s.find_entities_filtered{name='construction-robot'}) do n=n+1 local q=r.robot_order_queue local k='idle' if q and q[1] then k=N[q[1].type] or tostring(q[1].type) local t=q[1].target if t and t.valid then k=k..' '..(t.name=='entity-ghost' and 'ghost '..t.ghost_name or t.name) local d=((t.position.x-r.position.x)^2+(t.position.y-r.position.y)^2)^.5 far=far+d end end T[k]=(T[k] or 0)+1 end
rcon.print('in the air '..n..' mean way left '..math.floor(far/math.max(1,n))) local o={} for k,v in pairs(T) do o[#o+1]={v,k} end table.sort(o,function(a,b) return a[1]>b[1] end) for i=1,math.min(25,#o) do rcon.print(o[i][1]..' '..o[i][2]) end
local p=s.find_entities_filtered{name='item-request-proxy'} rcon.print('proxies '..#p) local P={} for _,e in pairs(p) do local t=e.proxy_target local k=t and t.name or '?' P[k]=(P[k] or 0)+1 end rcon.print(serpent.line(P))
rcon.print('to take up '..s.count_entities_filtered{to_be_deconstructed=true,force='player'})"""))
