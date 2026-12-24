-- machines, chests and hands in a box of a planet: on=vulcanus box=x0,y0,x1,y1
local kv=ARGS.kv local s=game.surfaces[kv.on] local x0,y0,x1,y1=kv.box:gsub('"',""):match("([%-%d]+),([%-%d]+),([%-%d]+),([%-%d]+)")
local names={} for k,v in pairs(defines.entity_status) do names[v]=k end
for _,e in pairs(s.find_entities_filtered{area={{tonumber(x0),tonumber(y0)},{tonumber(x1)+1,tonumber(y1)+1}}}) do local t=e.type
 if t=="entity-ghost" then rcon.print("ghost "..e.ghost_name.." "..e.position.x..","..e.position.y)
 elseif t=="assembling-machine" then local r=e.get_recipe() local o={} for _,c in pairs(e.get_inventory(defines.inventory.crafter_input).get_contents()) do o[#o+1]=c.name.."="..c.count end rcon.print(e.name.." "..e.position.x..","..e.position.y.." "..(r and r.name or "-").." "..tostring(names[e.status]).." made "..e.products_finished.." "..table.concat(o," "))
 elseif t=="logistic-container" or t=="container" then local o={} for _,c in pairs(e.get_inventory(1).get_contents()) do o[#o+1]=c.name.."="..c.count end rcon.print(e.name.." "..e.position.x..","..e.position.y.." "..table.concat(o," "))
 elseif t=="inserter" and e.held_stack.valid_for_read then rcon.print("hand "..e.position.x..","..e.position.y.." "..e.held_stack.name) end end
