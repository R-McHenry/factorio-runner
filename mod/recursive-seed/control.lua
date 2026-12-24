-- The rules of the two entities.
--
-- blueprint-deployer (a chest of one slot; a blueprint, a book or a deconstruction planner in it)
--   construction-robot > 0   on the green wire (on a red one it may be the stock speaking of real robots): when this comes true: lay what it holds, as ghosts, once. 1 = forced build
--                            (trees and rocks are ordered out), 2 = plain, 3 = superforce
--   signal-D > 0             patience: "true" means construction-robot >= D. A decider that adds one to itself while its
--                            conditions hold makes the count, so a cell waits D ticks of lasting surplus. Another page also
--                            waits D ticks from the last one laid
--   deconstruction-planner>0 when this comes true: order out the box signal-W by signal-H about the target
--   signal-I > 0             ... only the inserters in it: a bench that changes its trade gets new hands, for a hand that
--                            holds the old thing never lets go. 2 = all but the poles: an organ that dies and leaves its wires
--   signal-X, signal-Y       where, in tiles from the deployer (its tile is the blueprint's 0,0)
--   signal-R                 quarter turns clockwise
--   signal-P                 which page of a book (1 the first)
--   signal-S                 shy: see below
--   signal-U > 0             the page may be laid over what stands: better things of the same kind become upgrade orders
--   signal-C > 0             an empty deployer copies what another one on a wire with it holds:
--                            a blueprint cannot hold itself, so the wire hands it down
-- area-scanner (a constant combinator; its first section, switched off, holds X, Y, W, H:
--   a box W by H whose north-west tile is X,Y tiles from the scanner). Once a second it puts out:
--   each ore's amount in the box, signal-G ghosts (in the box and signal-M tiles round it), signal-B tiles that cannot be built on (water, cliffs),
--   signal-A 1 when something of ours stands on the probe tile U,V (an organ's telomere: long enough, no more)
--   signal-E enemy nests and worms (signal-E in its order: it looks for these alone), signal-N things of ours that stand there
local R, G = defines.wire_connector_id.circuit_red, defines.wire_connector_id.circuit_green
local V = {}
for _, l in ipairs{"X", "Y", "R", "P", "C", "W", "H", "D", "S", "U", "I"} do V[l] = {type = "virtual", name = "signal-" .. l} end
local BUILD, WRECK = {type = "item", name = "construction-robot"}, {type = "item", name = "deconstruction-planner"}
local MODE = {defines.build_mode.forced, defines.build_mode.normal, defines.build_mode.superforced}

local function setup()
  storage.dep = storage.dep or {}
  storage.scan = storage.scan or {}
  storage.log = storage.log or {}
  storage.n = storage.n or 0
end
script.on_init(setup)
script.on_configuration_changed(setup)

local function note(kind, e, more)
  storage.n = storage.n + 1
  more = more or {}
  more.k, more.t, more.x, more.y = kind, game.tick, math.floor(e.position.x), math.floor(e.position.y)
  storage.log[#storage.log + 1] = more
end

local function born(ev)
  local e = ev.entity or ev.destination
  if not (e and e.valid) then return end
  if e.name == "blueprint-deployer" then
    storage.dep[e.unit_number] = {e = e, on = false, off = false}
  elseif e.name == "area-scanner" then
    storage.scan[e.unit_number] = {e = e}
  end
end
local F = {{filter = "name", name = "blueprint-deployer"}, {filter = "name", name = "area-scanner"}}
script.on_event(defines.events.on_built_entity, born, F)
script.on_event(defines.events.on_robot_built_entity, born, F)
script.on_event(defines.events.on_space_platform_built_entity, born, F)
script.on_event(defines.events.script_raised_built, born, F)
script.on_event(defines.events.script_raised_revive, born, F)
script.on_event(defines.events.on_entity_cloned, born, F)

local function network(e, w)
  local n = e.get_circuit_network(w)
  return n and n.network_id
end

local function copy(d)
  local e, r, g = d.e, network(d.e, R), network(d.e, G)
  for u, o in pairs(storage.dep) do
    if o ~= d and o.e.valid then
      local s = o.e.get_inventory(defines.inventory.chest)[1]
      if s.valid_for_read and ((r and network(o.e, R) == r) or (g and network(o.e, G) == g)) then
        e.get_inventory(defines.inventory.chest)[1].set_stack(s)
        note("copy", e)
        return
      end
    end
  end
end

local function deploy(d, mode)
  local e = d.e
  local s = e.get_inventory(defines.inventory.chest)[1]
  if not s.valid_for_read then return false end
  local page = e.get_signal(V.P, R, G)
  if s.is_blueprint_book then
    local inv = s.get_inventory(defines.inventory.item_main)
    if page < 1 or page > #inv or not inv[page].valid_for_read then return false end
    s = inv[page]
  end
  if not s.is_blueprint then return false end
  local x, y, r = e.get_signal(V.X, R, G), e.get_signal(V.Y, R, G), e.get_signal(V.R, R, G) % 4
  local at = {e.position.x + x, e.position.y + y}
  local made = s.build_blueprint{surface = e.surface, force = e.force, position = at, direction = r * 4,
    build_mode = e.get_signal(V.U, R, G) > 0 and MODE[3] or MODE[mode] or MODE[1], skip_fog_of_war = false, raise_built = true}
  local r1 = network(e, R)
  if r1 then storage.last = storage.last or {} storage.last[r1] = game.tick end
  if #made > 0 or e.get_signal(V.C, R, G) == 0 then note("deploy", e, {p = page, dx = x, dy = y, r = r, n = #made, l = s.label}) else storage.again = (storage.again or 0) + 1 end
  return true
end

-- signal-S: a shy deployer keeps still for S ticks after any other one on its red wire has laid something, so that of many
-- brains that see the same full stock only one spends it
local function shy(d)
  local s, r = d.e.get_signal(V.S, R, G), network(d.e, R)
  if s <= 0 or not r then return false end
  local t = storage.last and storage.last[r]
  return t ~= nil and game.tick - t < s
end

local function wreck(d)
  local e = d.e
  local x, y = e.position.x + e.get_signal(V.X, R, G), e.position.y + e.get_signal(V.Y, R, G)
  local w, h = e.get_signal(V.W, R, G) / 2, e.get_signal(V.H, R, G) / 2
  if w <= 0 or h <= 0 then return end
  if e.get_signal(V.I, R, G) == 2 then   -- all but the poles: the wires over the place live on
    for _, o in pairs(e.surface.find_entities_filtered{force = e.force, area = {{x - w + .3, y - h + .3}, {x + w - .3, y + h - .3}}}) do
      if o.type ~= "electric-pole" and o.type ~= "entity-ghost" and o.type ~= "construction-robot" and o.type ~= "logistic-robot" then o.order_deconstruction(e.force) end
    end
  elseif e.get_signal(V.I, R, G) > 0 then   -- hands only
    for _, o in pairs(e.surface.find_entities_filtered{type = "inserter", force = e.force, area = {{x - w + .3, y - h + .3}, {x + w - .3, y + h - .3}}}) do o.order_deconstruction(e.force) end
  else e.surface.deconstruct_area{area = {{x - w + .3, y - h + .3}, {x + w - .3, y + h - .3}}, force = e.force} end
  note("wreck", e)
end

local function scan(e)
  local cb = e.get_control_behavior()
  if not cb then return end
  local a = cb.get_section(1)
  if not a then return end
  local p = {X = 0, Y = 0, W = 0, H = 0, M = 0, U = 0, V = 0, E = 0}
  for _, f in pairs(a.filters) do
    if f.value and f.value.name then
      local l = f.value.name:match("^signal%-(%u)$")
      if l and p[l] then p[l] = f.min end
    end
  end
  if p.W < 1 or p.H < 1 then return end
  local x, y = math.floor(e.position.x) + p.X, math.floor(e.position.y) + p.Y
  local area = {{x, y}, {x + p.W, y + p.H}}
  local s, sum = e.surface, {}
  if p.E > 0 then   -- a wide watch: nests only
    local n = s.count_entities_filtered{type = {"unit-spawner", "turret"}, force = "enemy", area = area}
    local b = cb.get_section(2) or cb.add_section()
    b.filters = n > 0 and {{value = {type = "virtual", name = "signal-E", quality = "normal"}, min = n}} or {}
    return
  end
  for _, o in pairs(s.find_entities_filtered{type = "resource", area = area}) do
    sum[o.name] = (sum[o.name] or 0) + o.amount
  end
  local out = {}
  for n, v in pairs(sum) do
    if prototypes.item[n] then
      out[#out + 1] = {value = {type = "item", name = n, quality = "normal"}, min = math.min(v, 2000000000)}
    end
  end
  local function put(l, v)
    if v > 0 then out[#out + 1] = {value = {type = "virtual", name = "signal-" .. l, quality = "normal"}, min = v} end
  end
  local wide = {{x - p.M, y - p.M}, {x + p.W + p.M, y + p.H + p.M}}
  put("G", s.count_entities_filtered{type = "entity-ghost", force = e.force, area = wide})
  put("B", s.count_tiles_filtered{collision_mask = "water_tile", area = area} + s.count_entities_filtered{type = "cliff", area = area})
  put("E", s.count_entities_filtered{type = {"unit-spawner", "turret"}, force = "enemy", area = area})
  put("N", s.count_entities_filtered{force = e.force, area = area} - s.count_entities_filtered{type = {"construction-robot", "logistic-robot"}, force = e.force, area = area}   -- a robot passing over is not a thing that stands there
    - s.count_entities_filtered{type = "entity-ghost", force = e.force, area = area})
  if p.U ~= 0 or p.V ~= 0 then   -- the probe: one tile, U,V from the scanner
    local t = {math.floor(e.position.x) + p.U + 0.5, math.floor(e.position.y) + p.V + 0.5}
    put("A", s.count_entities_filtered{force = e.force, position = t} - s.count_entities_filtered{type = "entity-ghost", force = e.force, position = t})
  end
  local b = cb.get_section(2) or cb.add_section()
  b.filters = out
end

script.on_nth_tick(15, function(ev)
  for u, d in pairs(storage.dep) do
    local e = d.e
    if not e.valid then
      storage.dep[u] = nil
    else
      if e.get_signal(V.C, R, G) > 0 and e.get_inventory(defines.inventory.chest).is_empty() then copy(d) end
      local n = e.get_signal(BUILD, G)
      if n > 0 and n >= e.get_signal(V.D, R, G) then
        local page = e.get_signal(V.P, R, G)   -- another page is another order: a page may rewrite the brain that laid it
        -- the count goes on over the change of pages, so patience is also kept from the last laying
        local rested = not d.at or game.tick - d.at >= e.get_signal(V.D, R, G)
        if d.on ~= page and rested and not shy(d) and deploy(d, n) then d.on, d.at = page, game.tick end
      else d.on = false end
      local w = e.get_signal(WRECK, R, G) > 0
      if w then   -- another box is another order
        local box = table.concat({e.get_signal(V.X, R, G), e.get_signal(V.Y, R, G), e.get_signal(V.W, R, G), e.get_signal(V.H, R, G)}, ",")
        if d.off ~= box then wreck(d) end
        d.off = box
      else d.off = false end
    end
  end
end)
script.on_nth_tick(60, function()
  for u, d in pairs(storage.scan) do
    if d.e.valid then scan(d.e) else storage.scan[u] = nil end
  end
end)

remote.add_interface("seed", {
  -- what a player does by hand: put a blueprint string into the deployer that stands at x,y
  import = function(x, y, text, surface)
    local e = game.surfaces[surface or "nauvis"].find_entity("blueprint-deployer", {x + 0.5, y + 0.5})
    if not e then return "no deployer at " .. x .. "," .. y end
    return e.get_inventory(defines.inventory.chest)[1].import_stack(text)
  end,
  log = function(from) local o = {} for i = from or 1, #storage.log do o[#o + 1] = storage.log[i] end return o end,
  count = function() return #storage.log end,
})
