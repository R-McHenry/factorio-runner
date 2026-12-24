-- power: cells left, reactor and accumulator picture, machines short of it, by status
local st={} for k,v in pairs(defines.entity_status) do st[v]=k end
local s=game.surfaces.gleba for _,q in pairs(s.find_entities_filtered{name={"nuclear-reactor","heating-tower"}}) do rcon.print(q.name.." T"..math.floor(q.temperature).." cells "..q.get_fuel_inventory().get_item_count()) end
for _,q in pairs(s.find_entities_filtered{name="steam-turbine"}) do rcon.print("turbine "..tostring(st[q.status]).." "..math.floor(q.position.x)..","..math.floor(q.position.y)) end
for _,q in pairs(s.find_entities_filtered{position={76.5,77.5},radius=1.2}) do local v=q.get_inventory(1) rcon.print(q.name.." "..(v and q.type:find("container") and v.get_item_count() or "")) end
local t={} for _,q in pairs(s.find_entities_filtered{force="player",name={"assembling-machine-1","assembling-machine-2","assembling-machine-3","electric-furnace","biochamber","chemical-plant","lab","agricultural-tower","electric-mining-drill"}}) do local r=q.type=="assembling-machine" and q.get_recipe() local k=q.name:sub(1,14)..(r and "/"..r.name or "").." "..tostring(st[q.status]) t[k]=(t[k] or "")..math.floor(q.position.x)..","..math.floor(q.position.y).." " end
for k,v in pairs(t) do rcon.print(k.." : "..v) end
