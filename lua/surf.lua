-- where recipes and entities may be made or stand. ARGS name ...
for _, w in ipairs(ARGS.words) do local r, e = prototypes.recipe[w], prototypes.entity[w]
rcon.print(w .. " recipe " .. serpent.line(r and r.surface_conditions) .. " needs " .. serpent.line(r and r.ingredients):gsub("type = \"item\", ", "") .. " entity " .. serpent.line(e and e.surface_conditions)) end
for _, t in ipairs{"planet-discovery-fulgora", "recycling", "lightning-collector", "electromagnetic-plant", "holmium-processing"} do local x = prototypes.technology[t] if x then local o = {} for _, q in pairs(x.effects) do o[#o + 1] = q.recipe or q.type end rcon.print(t .. ": " .. serpent.line(x.research_trigger) .. " " .. table.concat(o, ",")) end end
