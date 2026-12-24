-- plantable soil and wild trees by 32-cell chunk: tile name matches, nearest to at=x,y first
local ARGS=ARGS or {kv={},words={}} local s=game.surfaces.gleba local ax,ay=80,100
for _,p in pairs({{"yumako","yumako-tree"},{"jellynut","jellystem"}}) do local C={}
 local T={} for n in pairs(prototypes.tile) do if n:find(p[1]) then T[#T+1]=n end end
 local pl=prototypes.entity[p[2]] rcon.print(p[2].." tiles "..table.concat(T,","))
 for _,t in pairs(s.find_tiles_filtered{name=T}) do local k=math.floor(t.position.x/16)..","..math.floor(t.position.y/16) C[k]=C[k] or {0,0,t.position.x,t.position.y} C[k][1]=C[k][1]+1 end
 for _,t in pairs(s.find_entities_filtered{name=p[2]}) do local k=math.floor(t.position.x/16)..","..math.floor(t.position.y/16) C[k]=C[k] or {0,0,t.position.x,t.position.y} C[k][2]=C[k][2]+1 end
 local L={} for _,v in pairs(C) do if v[1]>=20 then v[5]=(v[3]-ax)^2+(v[4]-ay)^2 L[#L+1]=v end end table.sort(L,function(a,b) return a[5]<b[5] end)
 local r="" for i=1,math.min(16,#L) do local v=L[i] r=r..string.format(" %d,%d:%dt/%d (%d)",v[3],v[4],v[1],v[2],math.sqrt(v[5])) end rcon.print(r) end
