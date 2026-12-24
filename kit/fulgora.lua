-- Fulgora start (run 30). The library's kickoff kit, landed on a scrap-vault island of Fulgora at about -46,-100.
-- Differences from the standard kit, and why:
--  * the surface is fulgora; places are moved to the island (a pod chooses where it lands);
--  * planet-discovery-fulgora is known (lightning rods; the vault then unlocks recycling by its own trigger) and the
--    ice-melting recipe is enabled: the only water on Fulgora is ice, and the recipe normally comes with thrusters;
--  * extra: 2 recyclers (a recycler needs processing units, which only a recycler gives), 4 lightning rods, 18 accumulators
--    (the six solar panels make a fifth of their power here, and lightning strikes from the first night).
local S = game.planets['fulgora'].surface or game.planets['fulgora'].create_surface()
local N = game.surfaces.nauvis
local F = game.forces['player']
local BOOT = {{'roboport', -44, -87},
  {'solar-panel', -64.5, -116.5}, {'solar-panel', -61.5, -116.5}, {'solar-panel', -58.5, -116.5},
  {'solar-panel', -64.5, -119.5}, {'solar-panel', -61.5, -119.5}, {'solar-panel', -58.5, -119.5},
  {'accumulator', -55, -116}, {'accumulator', -55, -119},
  {'medium-electric-pole', -56.5, -117.5}, {'medium-electric-pole', -62.5, -114.5},
  {'medium-electric-pole', -62.5, -108.5}, {'medium-electric-pole', -62.5, -100.5},
  {'medium-electric-pole', -62.5, -92.5}, {'medium-electric-pole', -54.5, -89.5},
  {'medium-electric-pole', -46.5, -89.5}}
local ROBOTS = {{'construction-robot', 50}, {'logistic-robot', 50}}
local OIL = {{-32.5, -120.5}, {-28.5, -120.5}, {-24.5, -119.5}}
local OIL_AMOUNT = 300000
local CHESTS = {{-50.5, -88.5}, {-49.5, -88.5}, {-48.5, -88.5}, {-50.5, -86.5}, {-49.5, -86.5}, {-48.5, -86.5}}
local KIT = {{'roboport', 5}, {'assembling-machine-1', 3}, {'medium-electric-pole', 93},
  {'storage-chest', 10}, {'requester-chest', 10}, {'passive-provider-chest', 10},
  {'active-provider-chest', 1}, {'nuclear-reactor', 1}, {'uranium-fuel-cell', 100},
  {'heat-exchanger', 8}, {'steam-turbine', 10}, {'heat-pipe', 30}, {'offshore-pump', 4},
  {'iron-plate', 200}, {'copper-plate', 200}, {'iron-ore', 400}, {'copper-ore', 400},
  {'coal', 200}, {'stone', 200}, {'transport-belt', 200}, {'inserter', 50},
  {'long-handed-inserter', 20}, {'fast-inserter', 20}, {'pipe', 200}, {'iron-chest', 1},
  {'underground-belt', 20}, {'splitter', 10}, {'burner-mining-drill', 10},
  {'recycler', 2}, {'lightning-rod', 4}, {'accumulator', 18}}
local ON = {'worker-robots-speed-1', 'worker-robots-storage-1', 'steam-power', 'electronics', 'planet-discovery-fulgora'}
local OFF = {'worker-robots-speed-2', 'worker-robots-speed-3', 'worker-robots-speed-4',
  'worker-robots-speed-5', 'worker-robots-speed-6', 'worker-robots-speed-7',
  'worker-robots-storage-2', 'worker-robots-storage-3'}
local SPIDER = {-40, -115}
local SPIDER_ROBOTS = 10
local EQUIP = {'fission-reactor-equipment', 'personal-roboport-equipment', 'personal-roboport-equipment'}

local out = {ok = true, failed = {}}
if S.find_entity('roboport', {-44, -87}) then
  rcon.print(helpers.table_to_json({ok = false, why = 'the kit stands here already: a roboport'}))
  return
end
for cx = -5, 2 do
  for cy = -6, 1 do S.request_to_generate_chunks({cx * 32 + 16, cy * 32 + 16}, 0) end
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
for _, o in ipairs(OIL) do cleared = cleared + clear(o[1], o[2], 1.5) end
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
local port = S.find_entity('roboport', {-44, -87})
out.robots = 0
if port then
  local inv = port.get_inventory(defines.inventory.roboport_robot)
  for _, r in ipairs(ROBOTS) do out.robots = out.robots + inv.insert{name = r[1], count = r[2]} end
end
out.oil_wells = 0
for _, o in ipairs(OIL) do
  if S.create_entity{name = 'crude-oil', position = o, amount = OIL_AMOUNT} then
    out.oil_wells = out.oil_wells + 1
  else
    out.failed[#out.failed + 1] = 'crude-oil at ' .. o[1] .. ',' .. o[2]
  end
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
F.recipes['ice-melting'].enabled = true
F.set_spawn_position({-44, -80}, S)
F.chart(S, {{-160, -192}, {95, 63}})
out.robot_speed_bonus = F.worker_robots_speed_modifier
out.robot_cargo_bonus = F.worker_robots_storage_bonus
for _, p in pairs(game.players) do
  local c = p.character
  p.set_controller{type = defines.controllers.spectator}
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
