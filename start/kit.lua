-- Run 26: a copy of fk/library/kit/kickoff.lua, written by make_kit.py. Changed: the research, the stock (one time, counted from the drawings), robots and chests.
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
local ROBOTS = {{'construction-robot', 100}, {'logistic-robot', 250}}
local OIL = {{6.5, -9.5}, {11.5, -9.5}, {16.5, -9.5}}
local OIL_AMOUNT = 300000
local CHESTS = {{1.5, 4.5}, {2.5, 4.5}, {3.5, 4.5}, {4.5, 4.5}, {1.5, 5.5}, {2.5, 5.5}, {3.5, 5.5}, {4.5, 5.5}, {1.5, 6.5}, {2.5, 6.5}, {3.5, 6.5}, {4.5, 6.5}, {1.5, 7.5}, {2.5, 7.5}, {3.5, 7.5}, {4.5, 7.5}, {1.5, 8.5}, {2.5, 8.5}, {3.5, 8.5}, {4.5, 8.5}, {1.5, 9.5}, {2.5, 9.5}, {3.5, 9.5}, {4.5, 9.5}, {1.5, 10.5}, {2.5, 10.5}, {3.5, 10.5}, {4.5, 10.5}, {1.5, 13.5}, {2.5, 13.5}, {3.5, 13.5}, {4.5, 13.5}, {1.5, 14.5}, {2.5, 14.5}, {3.5, 14.5}, {4.5, 14.5}, {1.5, 15.5}, {2.5, 15.5}, {3.5, 15.5}, {4.5, 15.5}, {1.5, 16.5}, {2.5, 16.5}, {3.5, 16.5}, {4.5, 16.5}, {1.5, 17.5}, {2.5, 17.5}, {3.5, 17.5}, {4.5, 17.5}, {1.5, 18.5}, {2.5, 18.5}, {3.5, 18.5}, {4.5, 18.5}, {1.5, 19.5}, {2.5, 19.5}, {3.5, 19.5}, {4.5, 19.5}}
local KIT = {{'assembling-machine-3', 72, 'legendary'},
  {'asteroid-collector', 116, 'legendary'},
  {'beacon', 102, 'legendary'},
  {'bulk-inserter', 267, 'legendary'},
  {'calcite', 3050, 'normal'},
  {'carbon', 24050, 'normal'},
  {'cargo-bay', 7, 'legendary'},
  {'chemical-plant', 16, 'legendary'},
  {'copper-ore', 950, 'normal'},
  {'crusher', 26, 'legendary'},
  {'cryogenic-plant', 15, 'legendary'},
  {'efficiency-module-3', 20, 'legendary'},
  {'fast-inserter', 77, 'legendary'},
  {'firearm-magazine', 850, 'normal'},
  {'fluoroketone-cold-barrel', 451, 'normal'},
  {'foundry', 50, 'legendary'},
  {'fusion-generator', 29, 'legendary'},
  {'fusion-power-cell', 187, 'normal'},
  {'fusion-reactor', 9, 'legendary'},
  {'gun-turret', 66, 'legendary'},
  {'ice', 9050, 'normal'},
  {'iron-ore', 14050, 'normal'},
  {'long-handed-inserter', 15, 'legendary'},
  {'low-density-structure', 35400, 'normal'},
  {'pipe', 694, 'normal'},
  {'pipe-to-ground', 248, 'normal'},
  {'processing-unit', 35400, 'normal'},
  {'productivity-module-3', 165, 'legendary'},
  {'pump', 14, 'legendary'},
  {'railgun-turret', 162, 'legendary'},
  {'repair-pack', 3050, 'normal'},
  {'requester-chest', 36, 'normal'},
  {'roboport', 7, 'normal'},
  {'rocket-fuel', 35350, 'normal'},
  {'rocket-silo', 16, 'legendary'},
  {'rocket-turret', 110, 'legendary'},
  {'solar-panel', 12, 'legendary'},
  {'space-platform-foundation', 7133, 'normal'},
  {'space-platform-starter-pack', 3, 'normal'},
  {'speed-module-3', 404, 'legendary'},
  {'stack-inserter', 166, 'legendary'},
  {'stone-wall', 1652, 'legendary'},
  {'storage-chest', 7, 'normal'},
  {'substation', 84, 'legendary'},
  {'sulfur', 5050, 'normal'},
  {'thruster', 53, 'legendary'},
  {'turbo-splitter', 16, 'normal'},
  {'turbo-transport-belt', 994, 'normal'},
  {'turbo-underground-belt', 26, 'normal'}}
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
  local e = S.create_entity{name = 'storage-chest', quality = 'legendary', position = c, force = F, raise_built = true}
  if e then chests[#chests + 1] = e else out.failed[#out.failed + 1] = 'storage-chest at ' .. c[1] .. ',' .. c[2] end
end
out.chests = #chests
out.short = {}
local i = 1
for _, k in ipairs(KIT) do
  local left = k[2]
  while left > 0 and i <= #chests do
    local n = chests[i].get_inventory(defines.inventory.chest).insert{name = k[1], count = left, quality = k[3]}
    if n == 0 then i = i + 1 else left = left - n end
  end
  if left > 0 then out.short[#out.short + 1] = k[1] .. ':' .. left end
end

-- run 26: the research is given, once, at the start
F.research_all_technologies()
for n, l in pairs(helpers.json_to_table('{"railgun-damage-1": 1, "railgun-shooting-speed-1": 8, "physical-projectile-damage-7": 25, "laser-weapons-damage-7": 13, "stronger-explosives-7": 25}')) do F.technologies[n].level = l + 1 end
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
