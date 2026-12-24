-- Rounds ordered into every turret, ghosts and standing ones, as a blueprint with ammunition in it does; robots bring them. ARGS x ITEM=N below=M
local s, item, count, below = game.surfaces.nauvis, nil, nil, tonumber(ARGS.kv.below or 1)
for k, v in pairs(ARGS.kv) do if prototypes.item[k] then item, count = k, tonumber(v) end end
local net = game.forces.player.logistic_networks.nauvis if net then for _, w in pairs(net) do if w.get_item_count("piercing-rounds-magazine") > 120 then item = "piercing-rounds-magazine" end end end      -- the better round once there is a stock of it
local A = defines.inventory.turret_ammo local a, b, dry = 0, 0, 0
local function plan(n, c) return {{id = {name = n}, items = {in_inventory = {{inventory = A, stack = 0, count = c}}}}} end
for _, e in pairs(s.find_entities_filtered{type = "entity-ghost", ghost_type = "ammo-turret"}) do e.insert_plan = plan(item, e.position.y < -30 and e.position.x < -50 and 20 or count) a = a + 1 end
for _, e in pairs(s.find_entities_filtered{type = "ammo-turret", force = "player"}) do
  local inv = e.get_inventory(A) local held, now = inv.get_item_count(), inv[1].valid_for_read and inv[1].name or item
  if held == 0 then dry = dry + 1 end
  local count, below = count, below if e.position.y < -30 and e.position.x < -50 then count, below = 20, 14 end      -- the north-west, where the raids come
  if held < below and not s.find_entities_filtered{name = "item-request-proxy", position = e.position}[1] then
    s.create_entity{name = "item-request-proxy", position = e.position, force = e.force, target = e, modules = plan(now, count - held)} b = b + 1 end end
rcon.print(count .. " " .. item .. " ordered into " .. a .. " ghosts and " .. b .. " turrets; dry " .. dry)
