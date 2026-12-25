-- oil.lua: the oil machines, their fluids and output, and the tanks
local s=game.surfaces.nauvis local o={}
for _,e in pairs(s.find_entities_filtered{type="assembling-machine",force="player"}) do
 local r=e.get_recipe() local n=r and r.name
 if n and (n:find"solid" or n=="rocket-fuel" or n:find"cracking" or n:find"oil%-processing" or n:find"sulfur" or n:find"plastic") then
  local st="?" for k,v in pairs(defines.entity_status) do if v==e.status then st=k end end
  o[#o+1]=n.." "..e.position.x..","..e.position.y.." "..st.." "..serpent.line(e.get_fluid_contents()).." m"..e.get_module_inventory().get_item_count().." out"..e.get_output_inventory().get_item_count() end end
for _,t in pairs(s.find_entities_filtered{name="storage-tank",force="player"}) do o[#o+1]="tank "..t.position.x..","..t.position.y.." "..serpent.line(t.get_fluid_contents()) end
rcon.print(table.concat(o,"\n"))
