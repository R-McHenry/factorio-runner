local f = game.forces.player local n = 0 for _, t in pairs(f.technologies) do if t.researched then n = n + 1 end end
rcon.print(n.." known; now "..(f.current_research and f.current_research.name or "-").." "..math.floor(100*f.research_progress).."%; tick "..game.tick)
local st = f.get_item_production_statistics("nauvis")
for _, i in pairs{"iron-plate","copper-plate","steel-plate","stone-brick","electronic-circuit","automation-science-pack","logistic-science-pack","chemical-science-pack","advanced-circuit","plastic-bar","processing-unit","low-density-structure","rocket-fuel","rocket-part"} do
  local a = st.get_flow_count{name=i, category="input", precision_index=defines.flow_precision_index.ten_minutes} local b = st.get_flow_count{name=i, category="output", precision_index=defines.flow_precision_index.ten_minutes}
  if a + b > 0 then rcon.print(string.format("%-24s made %.1f used %.1f a minute, %d in all", i, a, b, st.get_input_count(i))) end end
rcon.print("pollution "..math.floor(game.surfaces.nauvis.get_total_pollution()).." evolution "..string.format("%.3f", game.forces.enemy.get_evolution_factor("nauvis")))
