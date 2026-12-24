-- Rounds ordered into every turret, ghosts and standing ones, as a blueprint with ammunition in it does; robots bring them. ARGS x ITEM=N below=M
-- The better round while there is a stock of it; orders for a round that ran out are taken back and given anew; driest and north-west first.
local s, count, below = game.surfaces.nauvis, 10, tonumber(ARGS.kv.below or 1)
for k, v in pairs(ARGS.kv) do if prototypes.item[k] then count = tonumber(v) end end
local A = defines.inventory.turret_ammo local F, P = "firearm-magazine", "piercing-rounds-magazine" local have = {[F] = 0, [P] = 0}
for _, w in pairs(game.forces.player.logistic_networks.nauvis or {}) do for k in pairs(have) do have[k] = math.max(have[k], w.get_item_count(k)) end end
local function plan(n, c) return {{id = {name = n}, items = {in_inventory = {{inventory = A, stack = 0, count = c}}}}} end
local a, b, dry, lost = 0, 0, 0, 0
local T = s.find_entities_filtered{type = "ammo-turret", force = "player"} local L = {}
for _, e in pairs(T) do local v = e.get_inventory(A) local h = v.get_item_count() if h == 0 then dry = dry + 1 end
  local nw = e.position.y < -30 and e.position.x < -50 local want, low = nw and 20 or count, nw and 12 or below
  local px = s.find_entities_filtered{name = "item-request-proxy", position = e.position}[1]
  if px and h < 3 then px.destroy() px = nil lost = lost + 1 end
  if h < low and not px then L[#L + 1] = {e, h, want, v[1].valid_for_read and v[1].name, h + (nw and 0 or 5)} end end
table.sort(L, function(x, y) return x[5] < y[5] end)
for _, q in ipairs(L) do local it = q[4] or (have[P] > 20 and P or F) local n = math.min(q[3] - q[2], have[it] > 150 and 20 or 8) if n > 0 and have[it] >= n then have[it] = have[it] - n
  s.create_entity{name = "item-request-proxy", position = q[1].position, force = q[1].force, target = q[1], modules = plan(it, n)} b = b + 1 end end
for _, e in pairs(s.find_entities_filtered{type = "entity-ghost", ghost_type = "ammo-turret"}) do e.insert_plan = plan(F, 8) a = a + 1 end
rcon.print("ordered into " .. a .. " ghosts and " .. b .. " turrets; dry " .. dry .. ", orders given anew " .. lost .. "; left " .. have[F] .. " " .. have[P])
