-- ITEM=N ...: robots lay N of each pack into the labs, shared evenly (no requester chest is left for the lab row)
local ARGS=ARGS or {kv={}} local s=game.surfaces.gleba local L=s.find_entities_filtered{type="lab",force="player"} local I=defines.inventory.lab_input local names=L[1].prototype.lab_inputs local r=""
for _,e in pairs(L) do for _,p in pairs(s.find_entities_filtered{name="item-request-proxy",position=e.position,radius=1}) do if p.proxy_target==e then p.destroy() end end
 local plan={} for i,n in pairs(names) do local c=ARGS.kv[n] and math.ceil(tonumber(ARGS.kv[n])/#L)-e.get_item_count(n) or 0 if c>0 then plan[#plan+1]={id={name=n},items={in_inventory={{inventory=I,stack=i-1,count=c}}}} r=r..n:sub(1,5).."+"..c.." " end end
 if #plan>0 then s.create_entity{name="item-request-proxy",position=e.position,force=e.force,target=e,modules=plan} end end rcon.print(#L.." labs "..r)
