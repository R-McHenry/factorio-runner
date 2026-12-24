-- what the silo holds for its next parts. No ARGS
for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{name = "rocket-silo"}) do rcon.print("tick " .. game.tick .. " parts " .. e.rocket_parts .. " pu " .. e.get_item_count("processing-unit") .. " lds " .. e.get_item_count("low-density-structure") .. " rf " .. e.get_item_count("rocket-fuel") .. " progress " .. e.crafting_progress) end
