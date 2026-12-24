-- the kit's spider as a second builder: its ten robots build from its own trunk, ten tiles from where they are needed.
-- `game --file sp.lua [ITEM=N ...]`, called every few seconds by the plan. No state is kept: what it does follows from the ghosts and its trunk.
-- ITEM=N: what it loads while there is nothing to build (the stages to come). Robots load it by the game's own item request.
local s, f = game.surfaces.nauvis, game.forces.player
local sp = s.find_entities_filtered{name = "spidertron"}[1] if not sp then rcon.print("no spider") return end
local DEPOT, R, TI = {x = 40, y = 3}, 13, defines.inventory.spider_trunk
local trunk = sp.get_inventory(TI) local T = {}
for _, c in pairs(trunk.get_contents()) do T[c.name] = (T[c.name] or 0) + c.count end
local ghosts, need, total = {}, {}, 0
for _, g in pairs(s.find_entities_filtered{type = "entity-ghost", force = f}) do
  local it = g.ghost_prototype.items_to_place_this[1]
  if it then ghosts[#ghosts + 1] = {g.position.x, g.position.y, it.name} need[it.name] = (need[it.name] or 0) + 1 total = total + 1 end
end
local function score(x, y)
  local n, c = 0, {}
  for _, g in ipairs(ghosts) do if math.abs(g[1] - x) <= R and math.abs(g[2] - y) <= R then
    local k = c[g[3]] or 0 if k < (T[g[3]] or 0) then c[g[3]] = k + 1 n = n + 1 end end end
  return n
end
local px, py = sp.position.x, sp.position.y
local here = score(px, py)
local proxy for _, p in pairs(s.find_entities_filtered{type = "item-request-proxy", position = sp.position, radius = 6}) do if p.proxy_target == sp then proxy = p end end
local FEW = total < 40 and 1 or 6      -- few left: the last ones may wait for what only its trunk holds
local home = math.abs(px - DEPOT.x) < 4 and math.abs(py - DEPOT.y) < 4
if #sp.autopilot_destinations > 0 then rcon.print("walking") return end
if here >= FEW and not (home and proxy) then rcon.print("builds " .. here .. " here") return end
local seen, best, bx, by = {}, 0, 0, 0
for _, g in ipairs(ghosts) do
  local cx, cy = math.floor(g[1] / 6) * 6 + 3, math.floor(g[2] / 6) * 6 + 3 local k = cx .. "," .. cy
  if not seen[k] then seen[k] = true local n = score(cx, cy) if n > best then best, bx, by = n, cx, cy end end
end
if best >= (home and total >= 40 and 15 or FEW) then
  if proxy then proxy.destroy() end
  sp.autopilot_destination = {bx, by} rcon.print("goes to " .. bx .. "," .. by .. " for " .. best) return
end
if not home then sp.autopilot_destination = DEPOT rcon.print("goes home, " .. total .. " ghosts") return end
if proxy then rcon.print("loading") return end
local want = {}
for k, v in pairs(ARGS.kv or {}) do want[k] = tonumber(v) end
for k, v in pairs(need) do want[k] = math.max(want[k] or 0, math.min(v, 100)) end
local net = s.find_logistic_network_by_position({42, 14}, f) or s.find_logistic_network_by_position({8, 8}, f)
local mods, slot, said = {}, 0, {}
local free = {} for i = 1, #trunk do if not trunk[i].valid_for_read then free[#free + 1] = i - 1 end end
for k, v in pairs(want) do
  local have = net and net.get_item_count(k) or 0
  local n = math.min(v - (T[k] or 0), have - (ARGS.kv and ARGS.kv[k] and 0 or 5)) local st = prototypes.item[k].stack_size
  if n >= 5 or (n > 0 and n == v - (T[k] or 0)) then
    said[#said + 1] = k .. " " .. n local at = {}
    while n > 0 and slot < #free do slot = slot + 1 local m = math.min(n, st) at[#at + 1] = {inventory = TI, stack = free[slot], count = m} n = n - m end
    if #at > 0 then mods[#mods + 1] = {id = {name = k}, items = {in_inventory = at}} end
  end
end
local out = {} if (T.wood or 0) > 0 then for i = 1, #trunk do local c = trunk[i] if c.valid_for_read and c.name == "wood" then out[#out + 1] = {inventory = TI, stack = i - 1, count = c.count} end end end
if #mods == 0 and #out == 0 then rcon.print("waits, " .. total .. " ghosts") return end
s.create_entity{name = "item-request-proxy", position = sp.position, force = f, target = sp, modules = mods, removal_plan = #out > 0 and {{id = {name = "wood"}, items = {in_inventory = out}}} or nil}
rcon.print((#out > 0 and "gives wood, " or "") .. "asks for " .. table.concat(said, ", "))
