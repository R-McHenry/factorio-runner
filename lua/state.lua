-- reading: research, power, robots, and what is made and eaten a minute over the last ten. ARGS: item names
local ARGS = ARGS or {words = {}, kv = {}}
local s, F = game.surfaces.nauvis, game.forces.player
local r = {} for _, t in pairs(F.research_queue) do r[#r + 1] = t.name end
local known = 0 for _, t in pairs(F.technologies) do if t.researched then known = known + 1 end end
rcon.print(string.format("tick %d (%.1f h) known %d, now %s %.0f%%, queue %s", game.tick, game.tick / 216000, known, F.current_research and F.current_research.name or "-", 100 * F.research_progress, table.concat(r, " ")))
local pole = s.find_entities_filtered{type = "electric-pole", force = F, limit = 1}[1]
local st, o = pole.electric_network_statistics, {}
local function rate(t, n, k) return t.get_flow_count{name = n, category = k, precision_index = defines.flow_precision_index.ten_minutes, count = false} end
local mk, us = 0, 0 for n in pairs(st.input_counts) do us = us + rate(st, n, "input") end for n in pairs(st.output_counts) do mk = mk + rate(st, n, "output") end
local net = s.find_entities_filtered{type = "roboport", force = F, limit = 1}[1].logistic_network
rcon.print(string.format("power used %.1f MW, made %.1f MW | robots: carriers %d of %d free, builders %d of %d free", us * 60 / 1e6 / 1, mk * 60 / 1e6, net.available_logistic_robots, net.all_logistic_robots, net.available_construction_robots, net.all_construction_robots))
local q = F.get_item_production_statistics(s)
for _, n in ipairs(#ARGS.words > 0 and ARGS.words or {"iron-ore", "copper-ore", "coal", "iron-plate", "copper-plate", "steel-plate", "electronic-circuit", "advanced-circuit", "plastic-bar", "automation-science-pack", "logistic-science-pack", "chemical-science-pack", "processing-unit", "low-density-structure", "rocket-fuel", "rocket-part"}) do
  o[#o + 1] = string.format("%s +%.0f -%.0f (made %d, in stock %d)", n, rate(q, n, "input"), rate(q, n, "output"), q.get_input_count(n), net.get_item_count(n)) end
rcon.print(table.concat(o, "\n"))
local left = {} for _, e in pairs(s.find_entities_filtered{type = "resource"}) do left[e.name] = (left[e.name] or 0) + e.amount end
rcon.print("in the ground: " .. serpent.line(left))
