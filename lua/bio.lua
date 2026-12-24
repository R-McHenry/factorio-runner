-- every biochamber and tower: recipe, crafts, state, fuel
local N={} for k,v in pairs(defines.entity_status) do N[v]=k end
for _,q in pairs(game.surfaces.gleba.find_entities_filtered{name={"biochamber","agricultural-tower"}}) do local f=q.get_fuel_inventory() local r=q.name=="biochamber" and q.get_recipe() rcon.print(math.floor(q.position.x)..","..math.floor(q.position.y).." "..(r and r.name or q.name).." made "..(r and q.products_finished or 0).." "..(N[q.status] or "?").." fuel "..(f and f.get_item_count() or 0)) end
