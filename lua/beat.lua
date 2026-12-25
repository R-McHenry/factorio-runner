-- written by make_beat.py from crawl, bench and arm (once a minute)
storage.said = {}
local function crawl() local ARGS = {words = {}, kv = {}} local rcon = {print = function(x) storage.said['crawl'] = x end}
-- The far builder: what a player at the map view does with the spider, one look at a time. A plan line calls it every few seconds.
if storage.crawl_off then rcon.print("the spider is on other duty") return end
-- Far work is every ghost, and everything ordered out, that no roboport's robots reach. At home the spider asks the network for what the far ghosts
-- need; loaded, it walks to the nearest one it can build, stays while its robots work there, goes on to the next, and comes home when nothing is
-- left that its trunk can build. It gives itself nothing. ARGS: home=X,Y (default 14,4) least=N (share of the need, in percent, that sends it off)
local s, f = game.surfaces.nauvis, game.forces.player
local A = ARGS or {} local kv = A.kv or {}
local hx, hy = (kv.home or '14,4'):match('(-?%d+),(-?%d+)') hx, hy = tonumber(hx), tonumber(hy)
local least = tonumber(kv.least or 60) / 100
local e for _, u in pairs(s.find_entities_filtered{name = 'spidertron', force = f}) do if u.entity_label == (kv.unit or 'kit-spider') then e = u end end
if not e then rcon.print('no spider') return end
do local p = e.get_requester_point() if p then p.enabled = math.abs(e.position.x - hx) < 60 and math.abs(e.position.y - hy) < 60 end end          -- it asks at home only: along the highway half the carriers flew after it
storage.crawl = storage.crawl or {} local st = storage.crawl[e.unit_number] or {mode = 'load', since = game.tick} storage.crawl[e.unit_number] = st
local ports = {}
for _, r in pairs(s.find_entities_filtered{type = 'roboport', force = f}) do if r.energy > 0 and r.logistic_network and r.logistic_network.all_construction_robots > 0 then ports[#ports + 1] = r.position end end
local function far(p) for _, q in pairs(ports) do if math.abs(p.x - q.x) < 55 and math.abs(p.y - q.y) < 55 then return false end end return true end
local ghosts, need, total = {}, {}, 0
for _, g in pairs(s.find_entities_filtered{type = 'entity-ghost', force = f}) do
  if far(g.position) then
    local it = g.ghost_prototype.items_to_place_this[1]
    ghosts[#ghosts + 1] = {g.position, it.name, it.count or 1}
    need[it.name] = (need[it.name] or 0) + (it.count or 1) total = total + (it.count or 1)
    for _, p in pairs(g.insert_plan or {}) do for _, i in pairs(p.items.in_inventory or {}) do need[p.id.name] = (need[p.id.name] or 0) + (i.count or 1) end end
  end
end
for _, g in pairs(s.find_entities_filtered{name = 'item-request-proxy', force = f}) do
  if far(g.position) and g.proxy_target and not g.proxy_target.name:find('spider') then
    for _, p in pairs(g.insert_plan or {}) do for _, i in pairs(p.items.in_inventory or {}) do local n = type(p.id.name) == 'string' and p.id.name or p.id.name.name
      need[n] = (need[n] or 0) + (i.count or 1) total = total + (i.count or 1) ghosts[#ghosts + 1] = {g.position, n, i.count or 1} end end
  end
end
local out = {} for _, d in pairs(s.find_entities_filtered{to_be_deconstructed = true, force = {f, 'neutral'}}) do if far(d.position) then out[#out + 1] = {d.position} end end
local trunk = e.get_inventory(defines.inventory.spider_trunk)
local net = s.find_logistic_network_by_position({hx, hy}, f)
local cell = e.logistic_cell local own = cell and cell.logistic_network
local function set(mode) if st.mode ~= mode then st.mode, st.since = mode, game.tick end end
local function d2(a, b) return (a.x - b.x) ^ 2 + (a.y - b.y) ^ 2 end
-- the lake east of home holds a spider fast (no ground for its legs): a way that crosses it goes round by its corners
local B, C = {34, -4, 100, 70}, {{26, -14}, {110, -14}, {110, 80}, {26, 80}}
local function wet(ax, ay, bx, by) local n = math.ceil(math.sqrt((ax - bx) ^ 2 + (ay - by) ^ 2) / 4) + 1
  for i = 0, n do local px, py = ax + (bx - ax) * i / n, ay + (by - ay) * i / n if px > B[1] and px < B[3] and py > B[2] and py < B[4] then return true end end return false end
local function near(x, y) local k, b = 1, 1e18 for i, c in pairs(C) do local d = (c[1] - x) ^ 2 + (c[2] - y) ^ 2 if d < b then k, b = i, d end end return k end
local function go(x, y)
  e.autopilot_destination = nil local p = e.position
  if wet(p.x, p.y, x, y) then local i, j = near(p.x, p.y), near(x, y) local turn = (j - i) % 4
    if turn == 3 then e.add_autopilot_destination(C[i]) else for k = 0, turn - 1 do e.add_autopilot_destination(C[(i + k - 1) % 4 + 1]) end end
    if i ~= j or wet(C[j][1], C[j][2], p.x, p.y) then e.add_autopilot_destination(C[j]) end end
  e.add_autopilot_destination{x, y} end
local function ask(items)
  local p = e.get_logistic_point(defines.logistic_member_index.spidertron_requester)
  local sec for _, q in pairs(p.sections) do if q.is_manual then sec = q break end end sec = sec or p.add_section()
  for i = sec.filters_count, 1, -1 do sec.clear_slot(i) end
  local i = 0 for n, c in pairs(items) do i = i + 1 sec.set_slot(i, {value = {type = 'item', name = n, quality = 'normal', comparator = '='}, min = c, max = c}) end
  p.trash_not_requested = true
end
local waited = (game.tick - st.since) / 60
if #e.autopilot_destinations > 0 then -- it is to walk: if it has not moved for half a minute, it goes to the nearest corner first
  local p = e.position if st.px and d2(p, {x = st.px, y = st.py}) < 4 then if game.tick - st.pt > 1800 then local c = C[near(p.x, p.y)] local d = e.autopilot_destinations local z = d[#d] e.autopilot_destination = nil e.add_autopilot_destination(c) e.add_autopilot_destination{z.x or z[1], z.y or z[2]} st.pt = game.tick rcon.print('freed') end
  else st.px, st.py, st.pt = p.x, p.y, game.tick end else st.px = nil end
local home = d2(e.position, {x = hx, y = hy}) < 25
if st.mode == 'load' then
  if not home then if #e.autopilot_destinations == 0 then go(hx, hy) end
  else
    local items, slots = {}, 0
    for n, c in pairs(need) do local k = math.min(c, prototypes.item[n].stack_size * 20) items[n] = k end
    items['construction-robot'] = 20
    if total + #out > 0 then
      ask(items)
      local has, could = 0, 0
      for n, c in pairs(need) do local t = trunk.get_item_count(n) has = has + math.min(t, c) could = could + math.min(c, t + (net and net.get_item_count(n) or 0)) end
      st.has, st.could = has, could
      local idle = trunk.get_item_count('construction-robot')
      if idle >= 8 and waited > 15 and ((has >= least * total and has >= 0.95 * could) or (#out > 0 and total == 0) or (has >= least * total and waited > 90)) then set('out') st.at = nil end
    else items = {['construction-robot'] = 20} ask(items) end
  end
end
if st.mode == 'out' then
  local here, best, bd = 0, nil, 1e18
  local bad = st.bad or {} local lack = {}
  for _, g in pairs(ghosts) do
    if trunk.get_item_count(g[2]) > 0 and not bad[math.floor(g[1].x / 16) .. ',' .. math.floor(g[1].y / 16)] then
      local d = d2(e.position, g[1]) if math.abs(e.position.x - g[1].x) < 19 and math.abs(e.position.y - g[1].y) < 19 then here = here + 1 end
      if d < bd then bd, best = d, g[1] end
    end
  end
  for _, g in pairs(out) do local d = d2(e.position, g[1]) if math.abs(e.position.x - g[1].x) < 19 and math.abs(e.position.y - g[1].y) < 19 then here = here + 1 end if d < bd then bd, best = d, g[1] end end
  local moving = #e.autopilot_destinations > 0
  if not best then st.idle = st.idle or game.tick if own and own.available_construction_robots >= own.all_construction_robots or game.tick - st.idle > 3600 then st.idle = nil set('home') st.bad = nil go(hx, hy) end
  elseif not moving then st.idle = nil
    if st.here ~= here then st.here, st.when = here, game.tick end
    local out_ = own and own.available_construction_robots < own.all_construction_robots * 0.5
    if here > 0 and (game.tick - (st.when or 0)) < 60 * (out_ and 400 or 40) then -- it works here, or its robots are still on the way
    elseif here > 0 then st.bad = bad bad[math.floor(best.x / 16) .. ',' .. math.floor(best.y / 16)] = true st.when = game.tick
    elseif own and own.available_construction_robots < own.all_construction_robots * 0.85 and (game.tick - (st.when or 0)) < 60 * 100 then -- its robots come back
    else local dx, dy = best.x - e.position.x, best.y - e.position.y local d = math.sqrt(dx * dx + dy * dy) local k = (d + 9) / d if d < 1 then k = 1 end go(e.position.x + dx * k, e.position.y + dy * k) st.when = game.tick end
  end
elseif st.mode == 'home' then
  if #e.autopilot_destinations == 0 then if home then set('load') ask{['construction-robot'] = 20} else go(hx, hy) end end
end
rcon.print(st.mode .. ' at ' .. math.floor(e.position.x) .. ',' .. math.floor(e.position.y) .. ' far ghosts ' .. #ghosts .. ' out ' .. #out .. ' has ' .. tostring(st.has) .. ' of ' .. total)

end
local function bench() local ARGS = {words = {}, kv = {}} local rcon = {print = function(x) storage.said['bench'] = x end}
-- the workbenches' keeper: a hand left holding what the bench's present recipe does not take is ordered up by robots, and its ghost is put back when it is gone. No item is made here; it is a deconstruction order and a ghost.
local s = game.surfaces.nauvis
storage.bench = storage.bench or {} local B = storage.bench
local n = 0
for _, c in pairs{{17, 46}, {17, 53}} do
  local m = s.find_entities_filtered{name = 'assembling-machine-2', area = {{c[1] - 1, c[2] - 1}, {c[1] + 2, c[2] + 2}}, force = 'player'}[1]
  local r = m and m.get_recipe()
  if r then local need = {} for _, i in pairs(r.ingredients) do need[i.name] = true end
    for _, h in pairs(s.find_entities_filtered{type = 'inserter', area = {{c[1] - 3, c[2] - 2}, {c[1] + 4, c[2] + 3}}, force = 'player'}) do
      if h.drop_target == m and h.held_stack.valid_for_read and not need[h.held_stack.name] and not h.to_be_deconstructed() then
        B[#B + 1] = {h.name, h.position.x, h.position.y, h.direction, h.quality.name} h.order_deconstruction('player') n = n + 1 end end end
end
for i = #B, 1, -1 do local b = B[i]
  if not s.find_entities_filtered{name = b[1], position = {b[2], b[3]}, radius = 0.4}[1] then
    if s.create_entity{name = 'entity-ghost', inner_name = b[1], position = {b[2], b[3]}, direction = b[4], force = 'player', quality = b[5]} then table.remove(B, i) end end end
if n > 0 then rcon.print(n .. ' hands ordered up') end

end
local function arm() local ARGS = {words = {'25'}, kv = {}} local rcon = {print = function(x) storage.said['arm'] = x end}
-- every gun turret that is low on rounds gets an order for more, which robots (the spider's, far from home) fill from stock. Where there has been fighting
-- (a kill within 70 tiles, or the two metal mines' own guards) it is asked up to N, elsewhere up to 10. ARGS: N [item]
local s, f = game.surfaces.nauvis, game.forces.player
local top, item = tonumber(ARGS.words[1] or 12), ARGS.words[2] or 'firearm-magazine' local n, low = 0, 0
local T, hot = s.find_entities_filtered{type = 'ammo-turret', force = f}, {}
for _, t in pairs(T) do if t.kills > 0 then hot[math.floor(t.position.x / 40) .. ',' .. math.floor(t.position.y / 40)] = true end end
local function near(p) if math.abs(p.x) > 300 then return true end local a, b = math.floor(p.x / 40), math.floor(p.y / 40) for i = -1, 1 do for j = -1, 1 do if hot[(a + i) .. ',' .. (b + j)] then return true end end end return false end
for _, t in pairs(T) do
  local want = near(t.position) and top or math.min(top, 10)
  local i = t.get_inventory(defines.inventory.turret_ammo) local have = 0 for _, c in pairs(i.get_contents()) do have = have + c.count end
  if have < want / 2 then low = low + 1
    if #s.find_entities_filtered{name = 'item-request-proxy', position = t.position, radius = 0.6} == 0 then
      s.create_entity{name = 'item-request-proxy', force = f, position = t.position, target = t, modules = {{id = {name = item}, items = {in_inventory = {{inventory = defines.inventory.turret_ammo, stack = 0, count = want - have}}}}}} n = n + 1
    end
  end
end
rcon.print(low .. ' low, ' .. n .. ' orders')

end
crawl() bench() if game.tick - (storage.armed or 0) >= 3600 then storage.armed = game.tick arm() end
rcon.print(serpent.line(storage.said))
