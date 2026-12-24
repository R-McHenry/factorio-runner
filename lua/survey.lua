-- BENCH / look: a coarse map of a planet. ARGS PLANET X0,Y0,X1,Y1 STEP [make]
local w = ARGS.words local P = game.planets[w[1]] local s = P.surface or P.create_surface()
local a, b, c, d = w[2]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") a, b, c, d = tonumber(a), tonumber(b), tonumber(c), tonumber(d) local st = tonumber(w[3])
if w[4] == "make" then s.request_to_generate_chunks({(a + c) / 2, (b + d) / 2}, math.ceil(math.max(c - a, d - b) / 64) + 1) s.force_generate_chunk_requests() return rcon.print(s.name .. " generated") end
local tiles = {}
for y = b, d, st do local r = {} for x = a, c, st do local t = s.get_tile(x, y) local ch = "."
  if t.collides_with("water_tile") or t.name:find("ocean") or t.name:find("oil") then ch = "~" end if not t.valid or t.name == "out-of-map" then ch = "?" end tiles[t.name] = (tiles[t.name] or 0) + 1
  local e = s.find_entities_filtered{area = {{x, y}, {x + st, y + st}}, type = "resource", limit = 1}[1] if e then ch = e.name:sub(1, 1) end
  if ch ~= "~" and not e and s.count_entities_filtered{area = {{x, y}, {x + st, y + st}}, type = {"simple-entity", "lightning-attractor", "cliff"}, limit = 1} > 0 then ch = "#" end r[#r + 1] = ch end
  rcon.print(string.format("%5d ", y) .. table.concat(r)) end
rcon.print(serpent.line(tiles)) rcon.print("spawn " .. serpent.line(game.forces.player.get_spawn_position(s)))
