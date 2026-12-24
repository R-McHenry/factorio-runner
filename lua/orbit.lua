-- the platforms: hold, what is missing, what works
local st = {} for k, v in pairs(defines.entity_status) do st[v] = k end
for _, p in pairs(game.forces.player.platforms) do if p.valid and p.hub then
  local s, t, g, c = p.surface, {}, {}, {} for _, i in pairs(p.hub.get_inventory(defines.inventory.hub_main).get_contents()) do t[#t+1] = i.name.."="..i.count end
  for _, e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost"}}) do g[e.ghost_name] = (g[e.ghost_name] or 0)+1 end
  for _, e in pairs(s.find_entities_filtered{type={"assembling-machine","furnace","asteroid-collector","thruster"}}) do local k = e.name.." "..(st[e.status] or "?") c[k] = (c[k] or 0)+1 end
  local G, C = {}, {} for k, v in pairs(g) do G[#G+1] = k.."="..v end for k, v in pairs(c) do C[#C+1] = k.." "..v end
  rcon.print(p.name.." at "..(p.space_location and p.space_location.name or "way").." floor "..s.count_tiles_filtered{name="space-platform-foundation"}.."\n hold "..table.concat(t," ").."\n ghosts "..table.concat(G," ").."\n "..table.concat(C,"; ")) end end
local f = game.forces.player rcon.print("rockets launched "..f.rockets_launched)
for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{type="rocket-silo"}) do rcon.print("silo parts "..e.rocket_parts.." status "..(st[e.status] or "?")) end
