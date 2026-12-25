-- machines of a surface that lack items: recipe, place, what is inside, what is missing
local s=game.surfaces[ARGS.words[1] or "fulgora"]
local out={}
for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","furnace"},force="player"}) do
  local r=e.get_recipe and e.get_recipe()
  if r then
    local t={}
    for _,i in pairs(r.ingredients) do
      local have
      if i.type=="fluid" then have=math.floor(e.get_fluid_count(i.name)) else
        have=e.get_item_count(i.name) end
      if have<i.amount then t[#t+1]=i.name.." "..have.."/"..i.amount end
    end
    local st="?"
    for k,v in pairs(defines.entity_status) do if v==e.status then st=k end end
    out[#out+1]=r.name.." @"..e.position.x..","..e.position.y.." "..st.." made "..(e.products_finished or 0).." lacks "..table.concat(t,", ")
  end
end
for _,l in ipairs(out) do rcon.print(l) end
