-- the silo's own buttons. ARGS: auto=yes|no (fly what platforms ask for by itself), to=NAME (launch the ready rocket, with what `carry` put aboard, to that platform)
local kv = ARGS.kv local e = game.surfaces.vulcanus.find_entities_filtered{name = 'rocket-silo'}[tonumber(kv.silo) or 1]
if kv.auto then e.use_transitional_requests = kv.auto == 'yes' rcon.print('auto ' .. kv.auto) end
local c = e.get_inventory(defines.inventory.rocket_silo_attached_cargo_unit) local t = {}
if c then for _, i in pairs(c.get_contents()) do t[#t + 1] = i.name .. ' ' .. i.count end end
rcon.print('status ' .. e.rocket_silo_status .. ' parts ' .. e.rocket_parts .. ' aboard ' .. table.concat(t, ', '))
if kv.to then for _, p in pairs(game.forces.player.platforms) do if p.name == kv.to then
  if e.rocket_silo_status ~= defines.rocket_silo_status.rocket_ready then rcon.print('not ready') return end
  if #t == 0 then rcon.print('nothing aboard') return end
  rcon.print('launched ' .. tostring(e.launch_rocket{type = defines.cargo_destination.station, station = p.hub})) end end end
