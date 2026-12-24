local s=game.surfaces.nauvis local T={}
for _,e in pairs(s.find_entities_filtered{type="furnace",force="player"}) do local k=math.floor(e.position.y/2)*2 local r=e.get_recipe() T[k]=T[k] or {n=0,w=0,x0=9999,x1=-9999,name=e.name} local t=T[k] t.n=t.n+1 if e.status==defines.entity_status.working then t.w=t.w+1 end t.x0=math.min(t.x0,e.position.x) t.x1=math.max(t.x1,e.position.x) t.r=r and r.name or t.r end
local o={} for k,t in pairs(T) do o[#o+1]=string.format("y%d %s %s x%d..%d %d/%d",k,t.name,t.r or "-",t.x0,t.x1,t.w,t.n) end table.sort(o) rcon.print(table.concat(o,"\n"))
