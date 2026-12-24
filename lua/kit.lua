-- Vulcanus start (run 28). The library's kit/kickoff.lua set up on vulcanus, all of it moved by @-20,-32@.
-- What was changed, and why, is in NOTES.md ("The start").
local S = game.planets.vulcanus.surface or game.planets.vulcanus.create_surface()
local F = game.forces['player']
local BOOT = {{'roboport', -12, -24},
  {'solar-panel', -11.5, -16.5}, {'solar-panel', -7.5, -16.5}, {'solar-panel', -3.5, -16.5},
  {'solar-panel', -11.5, -12.5}, {'solar-panel', -7.5, -12.5}, {'solar-panel', -3.5, -12.5},
  {'accumulator', 1, -17}, {'accumulator', 1, -13},
  {'medium-electric-pole', -11.5, -20.5}, {'medium-electric-pole', -9.5, -17.5},
  {'medium-electric-pole', -5.5, -17.5}, {'medium-electric-pole', -9.5, -13.5},
  {'medium-electric-pole', -5.5, -13.5}, {'medium-electric-pole', 1.5, -18.5},
  {'medium-electric-pole', 1.5, -14.5}}
local ROBOTS = {{'construction-robot', 50}, {'logistic-robot', 50}}
local CHESTS = {{-17.5, -23.5}, {-16.5, -23.5}, {-15.5, -23.5}, {-17.5, -22.5}, {-16.5, -22.5}, {-15.5, -22.5}}
local KIT = {{'roboport', 5}, {'assembling-machine-1', 3}, {'medium-electric-pole', 93},
  {'storage-chest', 10}, {'requester-chest', 10}, {'passive-provider-chest', 10},
  {'active-provider-chest', 1}, {'steam-turbine', 10}, {'offshore-pump', 4},
  {'foundry', 4}, {'solar-panel', 14}, {'chemical-science-pack', 75},
  {'iron-plate', 200}, {'copper-plate', 200}, {'iron-ore', 400}, {'copper-ore', 400},
  {'coal', 200}, {'stone', 200}, {'transport-belt', 200}, {'inserter', 50},
  {'long-handed-inserter', 20}, {'fast-inserter', 20}, {'pipe', 200}, {'iron-chest', 1},
  {'underground-belt', 20}, {'splitter', 10}, {'burner-mining-drill', 10}}
local ON = {'worker-robots-speed-1', 'worker-robots-storage-1', 'steam-power', 'electronics',
  'planet-discovery-vulcanus', 'oil-processing'}
local OFF = {'worker-robots-speed-2', 'worker-robots-speed-3', 'worker-robots-speed-4',
  'worker-robots-speed-5', 'worker-robots-speed-6', 'worker-robots-speed-7',
  'worker-robots-storage-2', 'worker-robots-storage-3'}
local SPIDER = {-6, -28}
local SPIDER_ROBOTS = 10
local EQUIP = {'fission-reactor-equipment', 'personal-roboport-equipment', 'personal-roboport-equipment'}

local out = {ok = true, failed = {}}
if S.find_entity('roboport', {-12, -24}) then
  rcon.print(helpers.table_to_json({ok = false, why = 'the kit stands here already: a roboport at -12,-24'}))
  return
end
for cx = -5, 6 do
  for cy = -4, 4 do S.request_to_generate_chunks({cx * 32 + 16, cy * 32 + 16}, 0) end
end
S.force_generate_chunk_requests()

local function clear(x, y, r)
  local n = 0
  for _, e in pairs(S.find_entities_filtered{area = {{x - r, y - r}, {x + r, y + r}}, type = {'tree', 'simple-entity'}}) do
    e.destroy() n = n + 1
  end
  return n
end
local cleared = 0
for _, b in ipairs(BOOT) do cleared = cleared + clear(b[2], b[3], b[1] == 'roboport' and 2.5 or 1.6) end
for _, c in ipairs(CHESTS) do cleared = cleared + clear(c[1], c[2], 0.6) end
cleared = cleared + clear(SPIDER[1], SPIDER[2], 2.5)
out.nature_cleared = cleared

out.built = 0
for _, b in ipairs(BOOT) do
  if S.create_entity{name = b[1], position = {b[2], b[3]}, force = F, raise_built = true} then
    out.built = out.built + 1
  else
    out.failed[#out.failed + 1] = b[1] .. ' at ' .. b[2] .. ',' .. b[3]
  end
end
local port = S.find_entity('roboport', {-12, -24})
out.robots = 0
if port then
  local inv = port.get_inventory(defines.inventory.roboport_robot)
  for _, r in ipairs(ROBOTS) do out.robots = out.robots + inv.insert{name = r[1], count = r[2]} end
end
local chests = {}
for _, c in ipairs(CHESTS) do
  local e = S.create_entity{name = 'storage-chest', position = c, force = F, raise_built = true}
  if e then chests[#chests + 1] = e else out.failed[#out.failed + 1] = 'storage-chest at ' .. c[1] .. ',' .. c[2] end
end
out.chests = #chests
out.short = {}
local i = 1
for _, k in ipairs(KIT) do
  local left = k[2]
  while left > 0 and i <= #chests do
    local n = chests[i].get_inventory(defines.inventory.chest).insert{name = k[1], count = left}
    if n == 0 then i = i + 1 else left = left - n end
  end
  if left > 0 then out.short[#out.short + 1] = k[1] .. ':' .. left end
end

for _, name in ipairs(ON) do
  local t = F.technologies[name]
  if t then t.researched = true else out.failed[#out.failed + 1] = 'no technology ' .. name end
end
for _, name in ipairs(OFF) do
  local t = F.technologies[name]
  if t then t.researched = false end
end
F.reset_technology_effects()
F.set_spawn_position({-10, -30}, S)
F.chart(S, {{-160, -128}, {223, 159}})
out.robot_speed_bonus = F.worker_robots_speed_modifier
out.robot_cargo_bonus = F.worker_robots_storage_bonus
for _, p in pairs(game.players) do
  local c = p.character
  p.set_controller{type = defines.controllers.spectator}
  p.teleport({-10, -30}, S)
  if c and c.valid then c.destroy() end
end

out.spider = nil
if S.count_entities_filtered{name = 'spidertron'} == 0 then
  local pos = S.find_non_colliding_position('spidertron', SPIDER, 16, 0.5)
  local e = pos and S.create_entity{name = 'spidertron', position = pos, force = F, raise_built = true}
  if e then
    e.entity_label = 'kit-spider'
    for _, n in ipairs(EQUIP) do
      if not e.grid.put{name = n} then out.failed[#out.failed + 1] = 'spider grid refused ' .. n end
    end
    local moved = 0
    if port then
      local src = port.get_inventory(defines.inventory.roboport_robot)
      local trunk = e.get_inventory(defines.inventory.spider_trunk)
      local n = math.min(SPIDER_ROBOTS, src.get_item_count('construction-robot'))
      if n > 0 then
        moved = trunk.insert{name = 'construction-robot', count = n}
        if moved > 0 then src.remove{name = 'construction-robot', count = moved} end
      end
    end
    out.spider = {x = e.position.x, y = e.position.y, robots = moved}
  else
    out.failed[#out.failed + 1] = 'spidertron near ' .. SPIDER[1] .. ',' .. SPIDER[2]
  end
end
out.ok = #out.failed == 0
out.tick = game.tick
rcon.print(helpers.table_to_json(out))
