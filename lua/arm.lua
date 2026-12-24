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
