-- reading only: one look at the base: power, robots, what is short, drills on empty ground, wells of trouble, research, platforms. ARGS: any word
local s, f = game.surfaces.vulcanus, game.forces.player local N = {} for k, v in pairs(defines.entity_status) do N[v] = k end
local out = {} local function P(x) out[#out + 1] = x end
P(string.format('t %.1f h  research %s %.0f%%', game.tick / 216000, f.current_research and f.current_research.name or '-', f.research_progress * 100))
local t = {steam = 0} for _, e in pairs(s.find_entities_filtered{name = 'steam-turbine'}) do t[N[e.status]] = (t[N[e.status]] or 0) + 1 t.steam = t.steam + (e.get_fluid_contents().steam or 0) / 10 end P('turbines ' .. serpent.line(t))
for _, n in pairs(f.logistic_networks.vulcanus or {}) do if #n.cells > 1 then P('robots carriers free ' .. n.available_logistic_robots .. '/' .. n.all_logistic_robots .. ' builders ' .. n.available_construction_robots .. '/' .. n.all_construction_robots)
  local c, low = n.get_contents(), {} local h = {} for _, i in pairs(c) do h[i.name] = (h[i.name] or 0) + i.count end
  for _, i in ipairs{'iron-plate', 'copper-plate', 'steel-plate', 'coal', 'calcite', 'plastic-bar', 'electronic-circuit', 'advanced-circuit', 'processing-unit', 'low-density-structure', 'rocket-fuel', 'carbon', 'stone', 'stone-brick', 'tungsten-ore', 'tungsten-carbide', 'tungsten-plate', 'space-science-pack', 'military-science-pack', 'production-science-pack', 'utility-science-pack', 'metallurgic-science-pack'} do low[#low + 1] = i .. ' ' .. (h[i] or 0) end P(table.concat(low, ', ')) end end
local d, g = 0, 0 for _, e in pairs(s.find_entities_filtered{type = 'mining-drill'}) do if N[e.status] == 'no_minable_resources' then d = d + 1 else g = g + 1 end end P('drills on ore ' .. g .. ', on nothing ' .. d)
local lab = {} for _, e in pairs(s.find_entities_filtered{type = 'lab'}) do lab[N[e.status]] = (lab[N[e.status]] or 0) + 1 end P('labs ' .. serpent.line(lab))
local gh = {} for _, e in pairs(s.find_entities_filtered{type = 'entity-ghost'}) do gh[e.ghost_name] = (gh[e.ghost_name] or 0) + 1 end P('ghosts ' .. serpent.line(gh))
local np = {} for _, e in pairs(s.find_entities_filtered{force = f}) do local st = e.status and N[e.status] if st == 'no_power' or st == 'low_power' then np[st] = (np[st] or 0) + 1 end end P('power ' .. serpent.line(np))
rcon.print(table.concat(out, '\n'))
