-- lack.lua RECIPE...: each machine of the recipe: where, state, what it holds
local s=game.surfaces.nauvis local N={} for k,v in pairs(defines.entity_status) do N[v]=k end local W={} for _,w in ipairs(ARGS.words) do W[w]=true end
local o={} for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","rocket-silo"},force="player"}) do local r=e.get_recipe() if r and W[r.name] then local c={} for _,i in pairs(r.ingredients) do c[#c+1]=i.name.."="..(i.type=="fluid" and math.floor(e.get_fluid_count(i.name)) or e.get_item_count(i.name)) end
 o[#o+1]=string.format("%s %d,%d %s %s",r.name,e.position.x,e.position.y,N[e.status],table.concat(c," ")) end end rcon.print(table.concat(o,"\n"))
