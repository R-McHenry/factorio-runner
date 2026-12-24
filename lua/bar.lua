-- chests that only pass raw goods on hold little: a bar on each, so that nothing fills up with ore. ARGS x,y=slots ...
local n = 0
for k, v in pairs(ARGS.kv) do
  local x, y = k:match('(-?%d+)_(-?%d+)') x = x or k:match('^(.-),') y = y or k:match(',(.-)$')
  for _, c in pairs(game.surfaces.nauvis.find_entities_filtered{type = {'logistic-container', 'container'}, area = {{tonumber(x), tonumber(y)}, {tonumber(x) + 1, tonumber(y) + 1}}}) do
    local i = c.get_inventory(defines.inventory.chest) if i.supports_bar() then i.set_bar(tonumber(v) + 1) n = n + 1 end
  end
end
rcon.print(n .. ' chests barred')
