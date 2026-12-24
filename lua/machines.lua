-- reading only: machines by recipe: how many work, and why the others stand. ARGS: x0 y0 x1 y1 (nothing: all)
local w = ARGS.words local a = w[4] and {{tonumber(w[1]), tonumber(w[2])}, {tonumber(w[3]), tonumber(w[4])}} or nil
local N = {} for k, v in pairs(defines.entity_status) do N[v] = k end local r = {}
for _, e in pairs(game.surfaces.vulcanus.find_entities_filtered{type = {'assembling-machine', 'furnace', 'mining-drill', 'lab', 'generator', 'rocket-silo', 'offshore-pump'}, area = a}) do
  local rc = (e.type == 'assembling-machine' or e.type == 'rocket-silo') and e.get_recipe() local k = e.name .. ' ' .. (rc and rc.name or '-') .. ': ' .. (N[e.status] or '?') r[k] = r[k] or {0} r[k][1] = r[k][1] + 1 r[k][2] = math.floor(e.position.x) .. ',' .. math.floor(e.position.y) end
local t = {} for k, v in pairs(r) do t[#t + 1] = string.format('%3d %s @%s', v[1], k, v[2]) end table.sort(t, function(a, b) return a:sub(5) < b:sub(5) end) rcon.print(table.concat(t, '\n'))
