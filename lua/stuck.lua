-- machines by name, recipe and status over the whole force
local names={} for k,v in pairs(defines.entity_status) do names[v]=k end
local s=game.surfaces.nauvis local c={}
for _,e in pairs(s.find_entities_filtered{force="player",type={"assembling-machine","furnace","lab","mining-drill","rocket-silo","roboport"}}) do
 local r="" if e.type=="assembling-machine" or e.type=="furnace" then local x=e.get_recipe() r=x and x.name or "-" end
 local k=e.name.." "..r.." "..(names[e.status] or "?") c[k]=c[k] or {n=0,p={}} c[k].n=c[k].n+1
 if #c[k].p<4 then table.insert(c[k].p,math.floor(e.position.x)..","..math.floor(e.position.y)) end
end
local o={} for k,v in pairs(c) do table.insert(o,k.." x"..v.n.." @"..table.concat(v.p," ")) end table.sort(o)
for _,e in pairs(s.find_entities_filtered{force="player",type="lab"}) do
 local t={} for _,i in pairs(e.get_inventory(defines.inventory.lab_input).get_contents()) do table.insert(t,i.name:sub(1,4).."="..i.count) end
 table.insert(o,"lab "..e.position.x..","..e.position.y.." "..table.concat(t," ")) end
rcon.print(table.concat(o,"\n"))
