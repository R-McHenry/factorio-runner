-- ITEM=N ...: robots lay goods into the ready rocket's cargo (a request on the silo, as a player's hand would drop them in)
local ARGS=ARGS or {kv={},words={}} local s=game.surfaces.gleba local e=s.find_entities_filtered{name="rocket-silo"}[1] local I=defines.inventory.rocket_silo_attached_cargo_unit local v=e.get_inventory(I)
if not v then rcon.print("no rocket stands ready") return end local slot,plan,n=0,{},0
for k,c in pairs(ARGS.kv) do if prototypes.item[k] then local left=tonumber(c)-v.get_item_count(k) local z=prototypes.item[k].stack_size local L={} while left>0 and slot<#v do if not v[slot+1].valid_for_read then local a=math.min(z,left) L[#L+1]={inventory=I,stack=slot,count=a} left=left-a n=n+a end slot=slot+1 end if #L>0 then plan[#plan+1]={id={name=k},items={in_inventory=L}} end end end
if n>0 then s.create_entity{name="item-request-proxy",position=e.position,force=e.force,target=e,modules=plan} end rcon.print(n.." ordered into the rocket")
