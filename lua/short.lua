-- machines that stand for want of something: where, what recipe, which ingredient is missing.
local s=game.surfaces.nauvis
local st=defines.entity_status
for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","rocket-silo"}}) do
  if e.status==st.item_ingredient_shortage or e.status==st.fluid_ingredient_shortage then
    local r=e.get_recipe() local m={}
    for _,i in pairs(r.ingredients) do
      local h
      if i.type=="fluid" then h=math.floor(e.get_fluid_count(i.name)) else h=e.get_item_count(i.name) end
      m[#m+1]=i.name.." "..h.."/"..i.amount
    end
    rcon.print(r.name.." @"..e.position.x..","..e.position.y.." "..table.concat(m,", ").." made "..e.products_finished)
  end
end
