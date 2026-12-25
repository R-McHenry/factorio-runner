-- A player's order to the robots: everything a machine's recipe still wants, straight into its inputs.   fill.lua at=X,Y [per=200]
local kv,s=ARGS.kv,game.surfaces.nauvis local X,Y=kv.at:match("(-?%d+),(-?%d+)") X,Y=tonumber(X),tonumber(Y)
local e=s.find_entities_filtered{area={{X-.9,Y-.9},{X+.9,Y+.9}},type="assembling-machine",force="player"}[1] if not e or not e.get_recipe() then rcon.print("no machine at "..kv.at) return end
local inv=e.get_inventory(defines.inventory.assembling_machine_input or 2) local o,m={},{} for i,g in ipairs(e.get_recipe().ingredients) do local h=inv.get_item_count(g.name) o[#o+1]=g.name.." "..h.."/"..g.amount
  local want=math.min(g.amount-h,tonumber(kv.per or 200),prototypes.item[g.name].stack_size) if want>0 then m[#m+1]={id={name=g.name},items={in_inventory={{inventory=2,stack=i-1,count=want}}}} end end
if e.item_request_proxy then rcon.print("asked already: "..table.concat(o,", ")) return end
if #m>0 then s.create_entity{name="item-request-proxy",position=e.position,force="player",target=e,modules=m} end rcon.print("F "..table.concat(o,", ").." crafting "..tostring(e.is_crafting()))
