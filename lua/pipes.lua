-- pipes in a box and what they hold. ARGS x0,y0,x1,y1
local s = game.surfaces[ARGS.kv.surface or "nauvis"] local a, b, c, d = ARGS.words[#ARGS.words]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)")
local dn = {[0] = "N", [4] = "E", [8] = "S", [12] = "W"}
for _, e in pairs(s.find_entities_filtered{area = {{a, b}, {c + 1, d + 1}}, type = {"pipe", "pipe-to-ground"}}) do
  local t = {} for k, v in pairs(e.get_fluid_contents()) do t[#t + 1] = k .. " " .. math.floor(v) end
  local n = {} local ok, q = pcall(function() return e.get_connected_fluid_entities and e.get_connected_fluid_entities() end) if ok and q then for _, x in pairs(q) do n[#n + 1] = x.name end end
  local ok2, u = pcall(function() local r = {} for i = 1, e.fluids_count do for _, pc in pairs(e.get_pipe_connections(i)) do r[#r + 1] = (pc.target and "ok" or "open") .. "@" .. math.floor(pc.target_position.x) .. "," .. math.floor(pc.target_position.y) end end return table.concat(r, " ") end) n[#n + 1] = ok2 and u or ("?" .. tostring(u):sub(1, 60))
  rcon.print(e.name .. " " .. math.floor(e.position.x) .. "," .. math.floor(e.position.y) .. " " .. (dn[e.direction] or "") .. " " .. table.concat(t, ",") .. " -> " .. table.concat(n, " ")) end
