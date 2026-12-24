-- After smelting bricks an odd piece of stone stays in a furnace and blocks it for good (a brick wants two). Asks the hub to take it out. ARGS go
local s,n=game.surfaces["platform-1"],0 local id=defines.inventory.crafter_input
for _,e in pairs(s.find_entities_filtered{type="furnace"}) do local i=e.get_inventory(id) if i and i[1].valid_for_read and i[1].name=="stone" then n=n+1
 for _,p in pairs(s.find_entities_filtered{name="item-request-proxy",position=e.position,radius=1}) do p.destroy() end
 s.create_entity{name="item-request-proxy",target=e,position=e.position,force="player",modules={},removal_plan={{id={name="stone"},items={in_inventory={{inventory=id,stack=0,count=i[1].count}}}}}} end end
rcon.print("furnaces with stray stone "..n)
