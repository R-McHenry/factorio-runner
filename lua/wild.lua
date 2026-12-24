-- wild plants in 40-cell squares (robot reach of the spider is about 21): name=PLANT, nearest to the base first
local ARGS=ARGS or {kv={},words={}} local s=game.surfaces.gleba for _,name in pairs({"jellystem","yumako-tree","iron-stromatolite","copper-stromatolite"}) do
local E=s.find_entities_filtered{name=name} local L={} while #E>0 do local b,bn for i=1,#E,math.max(1,math.floor(#E/60)) do local p=E[i].position local n=0 for _,q in pairs(E) do if math.abs(q.position.x-p.x)<20 and math.abs(q.position.y-p.y)<20 then n=n+1 end end if not bn or n>bn then b,bn=p,n end end
 L[#L+1]={bn,b.x,b.y,math.sqrt((b.x-80)^2+(b.y-100)^2)} local R={} for _,q in pairs(E) do if not (math.abs(q.position.x-b.x)<20 and math.abs(q.position.y-b.y)<20) then R[#R+1]=q end end E=R if #L>40 then break end end
table.sort(L,function(a,b) return a[1]/(a[4]+150)>b[1]/(b[4]+150) end) local r="" for i=1,math.min(9,#L) do r=r..string.format(" %d@%d,%d(%d)",L[i][1],L[i][2],L[i][3],L[i][4]) end rcon.print(name..r) end
