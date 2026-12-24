-- what each roboport on a surface holds: robots, charge, and the panels' state
local a = ... 
local s = game.surfaces[(type(a)=="table" and a.surface) or "vulcanus"]
local out = {}
for _, p in pairs(s.find_entities_filtered{type="roboport"}) do
  out[#out+1] = string.format("port %d,%d charge %.0f/%.0f MJ robots %s", p.position.x, p.position.y, p.energy/1e6, p.electric_buffer_size/1e6, serpent.line(p.get_inventory(defines.inventory.roboport_robot).get_contents()))
end
for _, u in pairs(s.find_entities_filtered{type="spider-vehicle"}) do
  out[#out+1] = "spider " .. serpent.line(u.position) .. " " .. serpent.line(u.get_inventory(defines.inventory.spider_trunk).get_contents())
end
out[#out+1] = "panels " .. s.count_entities_filtered{name="solar-panel"} .. " accumulators " .. s.count_entities_filtered{name="accumulator"}
local text = table.concat(out, "\n")
if rcon then rcon.print(text) end
return text
