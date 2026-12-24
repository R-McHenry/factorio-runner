-- every gun turret that is low on rounds gets an order for more, which robots (the spider's, far from home) fill from stock. ARGS: count [item]
local s, f = game.surfaces.nauvis, game.forces.player
local want, item = tonumber(ARGS.words[1] or 12), ARGS.words[2] or 'firearm-magazine' local n, low = 0, 0
for _, t in pairs(s.find_entities_filtered{type = 'ammo-turret', force = f}) do
  local i = t.get_inventory(defines.inventory.turret_ammo) local have = 0 for _, c in pairs(i.get_contents()) do have = have + c.count end
  if have < want / 2 then low = low + 1
    if #s.find_entities_filtered{name = 'item-request-proxy', position = t.position, radius = 0.6} == 0 then
      s.create_entity{name = 'item-request-proxy', force = f, position = t.position, target = t, modules = {{id = {name = item}, items = {in_inventory = {{inventory = defines.inventory.turret_ammo, stack = 0, count = want - have}}}}}} n = n + 1
    end
  end
end
rcon.print(low .. ' low, ' .. n .. ' orders')
