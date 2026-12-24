-- (slots from the far end: the trunk sorts itself towards the front) ITEM=N ... ordered into the spider's trunk (ammo=ITEM:N into its launchers) by the base's robots
local ARGS=ARGS or {kv={},words={}} local e for _,q in pairs(game.surfaces.gleba.find_entities_filtered{name="spidertron"}) do if q.entity_label==(ARGS.kv.unit or "kit-spider") then e=q end end
for _,p in pairs(e.surface.find_entities_filtered{name="item-request-proxy",position=e.position,radius=4}) do if p.proxy_target==e then p.destroy() end end
local inv=defines.inventory.spider_trunk local t=e.get_inventory(inv) local slot=#t local plan={} local n=0
for k,v in pairs(ARGS.kv) do if prototypes.item[k] then local left=tonumber(v)-t.get_item_count(k) local size=prototypes.item[k].stack_size local L={}
 while left>0 do while slot>=1 and t[slot].valid_for_read do slot=slot-1 end if slot<1 then break end local c=math.min(size,left) L[#L+1]={inventory=inv,stack=slot-1,count=c} slot=slot-1 left=left-c n=n+c end
 if #L>0 then plan[#plan+1]={id={name=k},items={in_inventory=L}} end end end
if ARGS.kv.ammo then local k,c=ARGS.kv.ammo:match("([%w-]+):(%d+)") local a=e.get_inventory(defines.inventory.spider_ammo) local L={} for i=1,#a do local h=a[i].valid_for_read and a[i].count or 0 if h<tonumber(c) then L[#L+1]={inventory=defines.inventory.spider_ammo,stack=i-1,count=tonumber(c)-h} n=n+tonumber(c)-h end end if #L>0 then plan[#plan+1]={id={name=k},items={in_inventory=L}} end end
if n>0 then e.surface.create_entity{name="item-request-proxy",position=e.position,force=e.force,target=e,modules=plan} end
rcon.print(n.." items ordered into the spider")
