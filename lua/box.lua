-- reads only: machines, hands and chests in a box: ARGS x,y,x2,y2 [on=SURFACE]
local a={} for v in ARGS.words[1]:gmatch("[^,]+") do a[#a+1]=tonumber(v) end local s=game.surfaces[ARGS.kv.on or "nauvis"] local N={} for k,v in pairs(defines.entity_status) do N[v]=k end
local function J(i) local t={} if i then for _,c in pairs(i.get_contents()) do t[#t+1]=c.count.." "..c.name..(c.quality~="normal" and "@"..c.quality or "") end end return table.concat(t,", ") end
for _,e in pairs(s.find_entities_filtered{area={{a[1],a[2]},{a[3],a[4]}}}) do local h
 if e.type=="inserter" then h=(e.held_stack.valid_for_read and e.held_stack.name.."x"..e.held_stack.count or "-") elseif e.type=="assembling-machine" then local r=e.get_recipe() h=(r and r.name or "-").." in: "..J(e.get_inventory(2)).." out: "..J(e.get_output_inventory()) elseif e.type=="logistic-container" or e.type=="container" then h=J(e.get_inventory(1)) elseif e.type=="furnace" then h="in: "..J(e.get_inventory(2)).." out: "..J(e.get_output_inventory()) end
 if h then rcon.print(e.name.." "..math.floor(e.position.x)..","..math.floor(e.position.y).." "..(e.status and N[e.status] or "").." "..h) end end
