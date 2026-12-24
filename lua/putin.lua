-- item=N at=x,y: robots carry an item into a machine's ingredient slots (carry fills the fuel slot of a biochamber)
local ARGS=ARGS or {kv={},words={}} local x,y=ARGS.kv.at:match("([%d-]+),([%d-]+)") local e
for _,q in pairs(game.surfaces.gleba.find_entities_filtered{type="assembling-machine",position={x+0.5,y+0.5},radius=2}) do if math.floor(q.position.x)==tonumber(x) and math.floor(q.position.y)==tonumber(y) then e=q end end
if not e then rcon.print("no machine there") return end
local name,n=ARGS.kv.item,tonumber(ARGS.kv.n or 1) local slot for i,g in pairs(e.get_recipe().ingredients) do if g.name==name then slot=i-1 end end
local fluids=0
local ok,err=pcall(function() e.surface.create_entity{name="item-request-proxy",position=e.position,force=e.force,target=e,modules={{id={name=name},items={in_inventory={{inventory=defines.inventory.crafter_input,stack=slot,count=n}}}}}} end)
local s="" for i,g in pairs(e.get_recipe().ingredients) do s=s.." "..i..g.name end
rcon.print(tostring(ok).." "..tostring(err).." slot "..tostring(slot).." of"..s)
