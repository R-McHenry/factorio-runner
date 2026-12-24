-- (only=ITEM: that alone) What the spider carries, ordered out by the base's robots (a removal request on its trunk, the same thing `carry ... out` makes): everything but its robots and what keep= names (keep=a:N,b:N)
local ARGS=ARGS or {kv={},words={}} local e for _,q in pairs(game.surfaces.gleba.find_entities_filtered{name="spidertron"}) do if q.entity_label==(ARGS.kv.unit or "kit-spider") then e=q end end
local keep={["construction-robot"]=1e9} for k,n in (ARGS.kv.keep or ""):gmatch("([%w-]+):(%d+)") do keep[k]=tonumber(n) end
for _,p in pairs(e.surface.find_entities_filtered{name="item-request-proxy",position=e.position,radius=4}) do if p.proxy_target==e then p.destroy() end end
local inv=defines.inventory.spider_trunk local t=e.get_inventory(inv) local L,n={},0
for i=1,#t do local st=t[i] if st.valid_for_read then local only=ARGS.kv.only local c=st.count if only and only~=st.name then c=0 end local k=keep[st.name] or 0 local s=math.min(k,c) keep[st.name]=k-s c=c-s
 if c>0 then L[st.name]=L[st.name] or {} local q=L[st.name] q[#q+1]={inventory=inv,stack=i-1,count=c} n=n+c end end end
local plan={} for k,v in pairs(L) do plan[#plan+1]={id={name=k},items={in_inventory=v}} end
if n>0 then e.surface.create_entity{name="item-request-proxy",position=e.position,force=e.force,target=e,modules={},removal_plan=plan} end
rcon.print(n.." items ordered out of the spider")
