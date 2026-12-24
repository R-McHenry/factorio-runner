-- box.lua x0 y0 x1 y1 : machines, chests and hands there with what they hold
local w=ARGS.words local s=game.surfaces.nauvis
for _,e in pairs(s.find_entities_filtered{area={{tonumber(w[1]),tonumber(w[2])},{tonumber(w[3]),tonumber(w[4])}}}) do if e.type~="entity-ghost" and not e.type:find("robot") and not e.type:find("pole") then local inv="" if e.type=="transport-belt" then local t={} for l=1,2 do for _,c in pairs(e.get_transport_line(l).get_contents()) do t[#t+1]=l..":"..c.name..c.count end end inv=table.concat(t," ") else for i=1,4 do local v=e.get_inventory(i) if v then for _,c in pairs(v.get_contents()) do inv=inv..c.name.." "..c.count.."; " end inv=inv.."| " end end end
local h=e.type=="inserter" and e.held_stack.valid_for_read and ("holds "..e.held_stack.name) or "" local r=e.type=="assembling-machine" and e.get_recipe() and e.get_recipe().name.." "..e.products_finished or ""
local st="" for k,v in pairs(defines.entity_status) do if v==e.status then st=k end end
rcon.print(e.name.." "..e.position.x..","..e.position.y.." "..st.." "..r.." "..h.." "..inv) end end
