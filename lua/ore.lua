-- what ore is left, by 64-cell square: count, cells
local s, g = game.surfaces.nauvis, {} for _, e in pairs(s.find_entities_filtered{type="resource"}) do local k = e.name.." "..math.floor(e.position.x/64)*64 ..","..math.floor(e.position.y/64)*64 g[k] = g[k] or {0,0} g[k][1] = g[k][1]+e.amount g[k][2] = g[k][2]+1 end
local o = {} for k, v in pairs(g) do if v[1] > 5000 then o[#o+1] = string.format("%s: %dk in %d", k, v[1]/1000, v[2]) end end table.sort(o) rcon.print(table.concat(o, "\n"))
local c = 0 for _ in s.get_chunks() do c = c + 1 end rcon.print(c.." chunks")
