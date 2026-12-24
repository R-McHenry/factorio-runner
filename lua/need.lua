-- every maker of a recipe: place, status, what it holds
local s=game.surfaces[ARGS.words[2] or 'nauvis'] local o={}
for _,a in pairs(s.find_entities_filtered{type={'assembling-machine','furnace','rocket-silo'}}) do local r=a.get_recipe() if r and r.name==ARGS.words[1] then
 local st for k,v in pairs(defines.entity_status) do if v==a.status then st=k end end
 local t={} local inv=a.get_inventory(defines.inventory.crafter_input) for _,x in pairs(inv.get_contents()) do t[#t+1]=x.name..'='..x.count end
 o[#o+1]=a.name..' '..math.floor(a.position.x)..','..math.floor(a.position.y)..' '..st..' '..a.products_finished..' '..table.concat(t,' ') end end
rcon.print(table.concat(o,'\n'))
