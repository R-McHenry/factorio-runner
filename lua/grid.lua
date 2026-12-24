local s = game.surfaces.nauvis local p = s.find_entities_filtered{type="electric-pole", force="player", limit=1}[1]
local st = p.electric_network_statistics local u, m = 0, 0
for n, _ in pairs(st.input_counts) do u = u + st.get_flow_count{name=n, category="input", precision_index=defines.flow_precision_index.one_minute} end
for n, _ in pairs(st.output_counts) do m = m + st.get_flow_count{name=n, category="output", precision_index=defines.flow_precision_index.one_minute} end
rcon.print(string.format("power: used %.1f MW, made %.1f MW", u*60/1e6, m*60/1e6))
local r = s.find_entities_filtered{name="nuclear-reactor"} for _, e in pairs(r) do rcon.print("reactor "..e.temperature.." fuel "..e.get_fuel_inventory().get_item_count().." spent "..e.get_burnt_result_inventory().get_item_count()) end
for _, e in pairs(s.find_entities_filtered{name="steam-turbine", limit=2}) do rcon.print("turbine energy "..e.energy_generated_last_tick*60/1e6) end
