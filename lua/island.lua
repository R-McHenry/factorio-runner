-- cut=yes: the kit's solar panels alone with three ports (copper wires taken off, as a player does with the wire tool); cut=no: the same wires back
local s = game.surfaces.nauvis local C = defines.wire_connector_id.pole_copper local n = 0
if ARGS.kv.cut == "yes" then
  local keep = {} local K = {{8,11},{10,14},{14,14},{10,18},{14,18},{21,13},{21,17},{10,25},{10,33},{10,39},{25,5},{25,0},{25,-9},{24,-17}} local P = {}
  for i, q in ipairs(K) do local e = s.find_entities_filtered{type = "electric-pole", position = {q[1] + .5, q[2] + .5}, radius = .6}[1] if e then keep[e.unit_number] = true P[i] = e else rcon.print("no pole " .. q[1] .. "," .. q[2]) end end
  storage.fk_cut = {}
  for _, e in pairs(P) do local w = e.get_wire_connector(C, true) for _, c in pairs(w.real_connections) do local o = c.target.owner
    if o.type == "electric-pole" and not keep[o.unit_number] then storage.fk_cut[#storage.fk_cut + 1] = {e, o} w.disconnect_from(c.target) n = n + 1 end end end
  for _, j in pairs{{4, 8}, {8, 9}, {9, 10}, {6, 11}, {11, 12}, {12, 13}, {13, 14}, {1, 2}, {2, 3}, {3, 6}, {2, 4}, {3, 5}} do if P[j[1]] and P[j[2]] then P[j[1]].get_wire_connector(C, true).connect_to(P[j[2]].get_wire_connector(C, true), false) end end
  rcon.print("cut " .. n)
elseif ARGS.kv.cut == "no" then for _, p in pairs(storage.fk_cut or {}) do if p[1].valid and p[2].valid then p[1].get_wire_connector(C, true).connect_to(p[2].get_wire_connector(C, true), false) n = n + 1 end end storage.fk_cut = nil rcon.print("joined " .. n) end
for _, p in pairs(s.find_entities_filtered{type = "roboport"}) do rcon.print("port " .. p.position.x .. "," .. p.position.y .. string.format(" %.1f MJ", p.energy / 1e6)) end
