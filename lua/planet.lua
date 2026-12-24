-- BENCH / look: a planet's works: ring by lane, machines by state, what was made, power. ARGS SURFACE X,Y(a belt of the ring) ITEM...
local s = game.surfaces[ARGS.words[1]] local f = game.forces.player local names = {} for k, v in pairs(defines.entity_status) do names[v] = k end
local x, y = ARGS.words[2]:match("(-?%d+),(-?%d+)")
local e = s.find_entities_filtered{area = {{tonumber(x), tonumber(y)}, {tonumber(x) + 1, tonumber(y) + 1}}, type = "transport-belt"}[1]
if e then for i = 1, 2 do local b, seen, c, sum, len = e, {}, {}, 0, 0
  while b and not seen[b.unit_number] do seen[b.unit_number] = true len = len + 1 for _, q in pairs(b.get_transport_line(i).get_contents()) do c[q.name] = (c[q.name] or 0) + q.count sum = sum + q.count end b = b.belt_neighbours.outputs[1] end
  local t = {} for k, v in pairs(c) do t[#t + 1] = {k, v} end table.sort(t, function(a, b) return a[2] > b[2] end) for k, v in pairs(t) do t[k] = v[1] .. " " .. v[2] end rcon.print("lane " .. i .. ": " .. sum .. " of " .. len * 4 .. ": " .. table.concat(t, ", ")) end end
local by = {} for _, e in pairs(s.find_entities_filtered{force = f, type = {"assembling-machine", "furnace", "mining-drill", "rocket-silo", "lab"}}) do
  local r = e.type == "assembling-machine" and e.get_recipe() and e.get_recipe().name or e.name .. (e.type == "furnace" and e.get_recipe() and (" " .. e.get_recipe().name) or "") by[r] = by[r] or {} local st = names[e.status] or "?" by[r][st] = (by[r][st] or 0) + 1 end
local o = {} for k, v in pairs(by) do local t = {} for a, b in pairs(v) do t[#t + 1] = a .. " " .. b end o[#o + 1] = k .. ": " .. table.concat(t, ", ") end table.sort(o) rcon.print(table.concat(o, "\n"))
local st = f.get_item_production_statistics(s) o = {} for k, v in pairs(st.input_counts) do o[#o + 1] = k .. " " .. v end table.sort(o) rcon.print("made: " .. table.concat(o, ", "))
local a, n = 0, 0 for _, x in pairs(s.find_entities_filtered{name = "accumulator"}) do a = a + x.energy n = n + 1 end rcon.print(string.format("tick %d; %d accumulators hold %.0f MJ", game.tick, n, a / 1e6))
local g = {} for _, e in pairs(s.find_entities_filtered{type = "entity-ghost"}) do g[e.ghost_name] = (g[e.ghost_name] or 0) + 1 end rcon.print("ghosts " .. serpent.line(g))
