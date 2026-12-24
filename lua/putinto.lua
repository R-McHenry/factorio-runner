-- item=N n=K at=x,y: robots (the base's or the spider's) put items into a chest
local ARGS=ARGS or {kv={},words={}} local x,y=ARGS.kv.at:match("([%d-]+),([%d-]+)") local s=game.surfaces.gleba local e
for _,q in pairs(s.find_entities_filtered{type={"container","logistic-container"},position={tonumber(x)+0.5,tonumber(y)+0.5},radius=0.4}) do e=q end
if not e then rcon.print("no chest there") return end
for _,p in pairs(s.find_entities_filtered{name="item-request-proxy",position=e.position,radius=0.4}) do p.destroy() end
local left,size,L,i=tonumber(ARGS.kv.n),prototypes.item[ARGS.kv.item].stack_size,{},0 local v=e.get_inventory(1)
while left>0 and i<#v do if not v[i+1].valid_for_read then local c=math.min(size,left) L[#L+1]={inventory=1,stack=i,count=c} left=left-c end i=i+1 end
s.create_entity{name="item-request-proxy",position=e.position,force=e.force,target=e,modules={{id={name=ARGS.kv.item},items={in_inventory=L}}}} rcon.print("ordered in")
