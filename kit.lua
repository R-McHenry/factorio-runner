-- one-patch (run 08): the library's kit with the three home wells moved out, plus one patch of each ore
-- 330 to 440 tiles from home and nothing else on the map (mapgen.json turns every natural resource off).
-- The kit kickoff: Rory's starting kit set up on a fresh nauvis, in one generic Lua call (X14).
-- Carried from v5's kickoff_setup (4.0.39) as data: the bootstrap built directly (there are no
-- robots before the roboport stands) with 50 construction and 50 logistic robots, three crude-oil
-- wells north of spawn, six storage chests holding the kit, the starter research (robot speed 1
-- and cargo 1 only, steam power and electronics), and the kit's spidertron with its grid filled
-- and 10 construction robots moved into its trunk. It registers nothing and keeps nothing in
-- storage (X15); a map where the kit's roboport already stands at 8,8 refuses it. It prints one
-- JSON line: what it built, what failed and where.
--
-- A copy of this file is the way to change the kit. `fk.planner.game.start(kickoff=...)` runs it
-- on a new map and saves the result as save state `start`; a plan may run it itself with
-- `game --file` on a game started from save state `bare`.
local S = game.get_surface('nauvis')
local F = game.forces['player']
local BOOT = {{'roboport', 8, 8},
  {'solar-panel', 8.5, 15.5}, {'solar-panel', 12.5, 15.5}, {'solar-panel', 16.5, 15.5},
  {'solar-panel', 8.5, 19.5}, {'solar-panel', 12.5, 19.5}, {'solar-panel', 16.5, 19.5},
  {'accumulator', 21, 15}, {'accumulator', 21, 19},
  {'medium-electric-pole', 8.5, 11.5}, {'medium-electric-pole', 10.5, 14.5},
  {'medium-electric-pole', 14.5, 14.5}, {'medium-electric-pole', 10.5, 18.5},
  {'medium-electric-pole', 14.5, 18.5}, {'medium-electric-pole', 21.5, 13.5},
  {'medium-electric-pole', 21.5, 17.5}}
local ROBOTS = {{'construction-robot', 50}, {'logistic-robot', 50}}
local OIL = {}
local OIL_AMOUNT = 300000
local CHESTS = {{2.5, 8.5}, {3.5, 8.5}, {4.5, 8.5}, {2.5, 9.5}, {3.5, 9.5}, {4.5, 9.5}}
local KIT = {{'roboport', 5}, {'assembling-machine-1', 3}, {'medium-electric-pole', 93},
  {'storage-chest', 10}, {'requester-chest', 10}, {'passive-provider-chest', 10},
  {'active-provider-chest', 1}, {'nuclear-reactor', 1}, {'uranium-fuel-cell', 100},
  {'heat-exchanger', 8}, {'steam-turbine', 10}, {'heat-pipe', 30}, {'offshore-pump', 4},
  {'iron-plate', 200}, {'copper-plate', 200}, {'iron-ore', 400}, {'copper-ore', 400},
  {'coal', 200}, {'stone', 200}, {'transport-belt', 200}, {'inserter', 50},
  {'long-handed-inserter', 20}, {'fast-inserter', 20}, {'pipe', 200}, {'iron-chest', 1},
  {'underground-belt', 20}, {'splitter', 10}, {'burner-mining-drill', 10}}
local ON = {'worker-robots-speed-1', 'worker-robots-storage-1', 'steam-power', 'electronics'}
local OFF = {'worker-robots-speed-2', 'worker-robots-speed-3', 'worker-robots-speed-4',
  'worker-robots-speed-5', 'worker-robots-speed-6', 'worker-robots-speed-7',
  'worker-robots-storage-2', 'worker-robots-storage-3'}
local SPIDER = {14, 4}
local SPIDER_ROBOTS = 10
local EQUIP = {'fission-reactor-equipment', 'personal-roboport-equipment', 'personal-roboport-equipment'}

local out = {ok = true, failed = {}}
if S.find_entity('roboport', {8, 8}) then
  rcon.print(helpers.table_to_json({ok = false, why = 'the kit stands here already: a roboport at 8,8'}))
  return
end
for cx = -3, 2 do
  for cy = -3, 2 do S.request_to_generate_chunks({cx * 32 + 16, cy * 32 + 16}, 0) end
end
S.force_generate_chunk_requests()

-- the patches: name, centre, radius, total. One each; they have to last the whole run.
local PATCH = {{'iron-ore', 430, 0, 36, 12000000}, {'copper-ore', -420, 0, 34, 10000000},
  {'coal', 40, -420, 32, 6000000}, {'stone', 120, -340, 24, 3000000}, {'uranium-ore', 330, -320, 18, 1000000}}
local WELLS = {60, 430, 12, 600000}
out.patches = {}
for i, p in ipairs(PATCH) do
  local name, X, Y, R, total = p[1], p[2], p[3], p[4], p[5]
  S.request_to_generate_chunks({X, Y}, 2) S.force_generate_chunk_requests()
  local cells, sum = {}, 0
  for dx = -R - 6, R + 6 do for dy = -R - 6, R + 6 do
    local a = math.atan2(dy, dx)
    local edge = R + 3 * math.sin(3 * a + i) + 2 * math.sin(5 * a + 2 * i)
    local d = math.sqrt(dx * dx + dy * dy)
    if d < edge then local w = 1.25 - d / edge cells[#cells + 1] = {X + dx, Y + dy, w} sum = sum + w end
  end end
  local n = 0
  for _, c in ipairs(cells) do
    local t = S.get_tile(c[1], c[2])
    if not t.collides_with('water_tile') then
      S.create_entity{name = name, position = {c[1] + 0.5, c[2] + 0.5}, amount = math.ceil(total * c[3] / sum), snap_to_tile_center = false, enable_tree_removal = false, enable_cliff_removal = false}
      n = n + 1
    end
  end
  out.patches[name] = n
end
do
  local X, Y, n, amount = WELLS[1], WELLS[2], WELLS[3], WELLS[4]
  S.request_to_generate_chunks({X, Y}, 2) S.force_generate_chunk_requests()
  for k = 0, n - 1 do
    local c, r = k % 4, math.floor(k / 4)
    S.create_entity{name = 'crude-oil', position = {X - 13.5 + 9 * c + (r % 2) * 2, Y - 9.5 + 9 * r}, amount = amount}
  end
  out.patches['crude-oil'] = n
end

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
local port = S.find_entity('roboport', {8, 8})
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
