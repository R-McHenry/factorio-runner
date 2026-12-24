-- the pole networks: how many poles in each, one place; and what stands outside every one
local s = game.surfaces.nauvis local n, at = {}, {}
for _, p in pairs(s.find_entities_filtered{type="electric-pole", force="player"}) do local k = p.electric_network_id or 0 n[k] = (n[k] or 0) + 1 at[k] = at[k] or {} if #at[k] < 6 then at[k][#at[k]+1] = math.floor(p.position.x)..","..math.floor(p.position.y) end end
for k, v in pairs(n) do rcon.print("net "..k..": "..v.." poles at "..table.concat(at[k], " ")) end
local c = {} for _, e in pairs(s.find_entities_filtered{force="player"}) do if e.status == defines.entity_status.no_power then c[#c+1] = e.name.."@"..math.floor(e.position.x)..","..math.floor(e.position.y) end end
rcon.print(#c.." without power: "..table.concat(c, " "):sub(1, 700))
