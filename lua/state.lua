-- the base at a glance: stock, ghosts, power, reactor, science, enemies
local s = game.surfaces.nauvis local f = game.forces.player
local st = {}
for _, n in pairs(f.logistic_networks["nauvis"] or {}) do for _, c in pairs(n.get_contents()) do st[c.name] = (st[c.name] or 0) + c.count end
  rcon.print("net: robots " .. n.available_construction_robots .. "/" .. n.all_construction_robots .. " logi " .. n.available_logistic_robots .. "/" .. n.all_logistic_robots) end
local t = {} for k, v in pairs(st) do t[#t + 1] = k .. " " .. v end table.sort(t) rcon.print("stock: " .. table.concat(t, ", "))
local g = {} for _, e in pairs(s.find_entities_filtered{type = "entity-ghost"}) do g[e.ghost_name] = (g[e.ghost_name] or 0) + 1 end
t = {} for k, v in pairs(g) do t[#t + 1] = k .. " " .. v end table.sort(t) rcon.print("ghosts: " .. table.concat(t, ", "))
for _, r in pairs(s.find_entities_filtered{type = "reactor"}) do rcon.print("reactor " .. math.floor(r.temperature) .. "C fuel " .. r.get_fuel_inventory().get_item_count() .. " spent " .. r.get_burnt_result_inventory().get_item_count()) end
local p = s.find_entities_filtered{type = "electric-pole", limit = 1}[1]
if p then local q, o = 0, 0 local fs = p.electric_network_statistics
  for k in pairs(fs.input_counts) do q = q + fs.get_flow_count{name = k, category = "input", precision_index = defines.flow_precision_index.one_minute} end
  for k in pairs(fs.output_counts) do o = o + fs.get_flow_count{name = k, category = "output", precision_index = defines.flow_precision_index.one_minute} end
  rcon.print(string.format("power: used %.1f MW made %.1f MW", q * 60 / 1e6, o * 60 / 1e6)) end
rcon.print("research: " .. (f.current_research and (f.current_research.name .. " " .. math.floor(f.research_progress * 100) .. "%") or "none"))
local n = 0 for _, x in pairs(f.technologies) do if x.researched then n = n + 1 end end
local fs = f.get_item_production_statistics(s) t = {}
for _, k in pairs{"iron-plate", "copper-plate", "steel-plate", "electronic-circuit", "advanced-circuit", "processing-unit", "plastic-bar", "sulfur", "engine-unit", "automation-science-pack", "logistic-science-pack", "military-science-pack", "chemical-science-pack", "production-science-pack", "utility-science-pack", "medium-electric-pole"} do
  t[#t + 1] = string.format("%s %d (%.1f/min)", k, fs.get_input_count(k), fs.get_flow_count{name = k, category = "input", precision_index = defines.flow_precision_index.ten_minutes}) end
rcon.print("techs " .. n .. "; made: " .. table.concat(t, ", "))
local near = s.find_nearest_enemy{position = {0, 30}, max_distance = 600}
rcon.print(string.format("enemies: evolution %.3f, nearest %s, lost %s", game.forces.enemy.get_evolution_factor(s), near and (near.name .. " " .. math.floor(near.position.x) .. "," .. math.floor(near.position.y)) or "none", serpent.line(f.get_kill_count_statistics(s).output_counts)))
