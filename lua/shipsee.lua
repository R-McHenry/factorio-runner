-- a platform's state, engine fluids, schedule, and what its hub still asks for. ARGS: name=P
for _,p in pairs(game.forces.player.platforms) do if not ARGS.kv.name or p.name==ARGS.kv.name then local st={} for k,v in pairs(defines.space_platform_state) do st[v]=k end
local o={p.name..' '..st[p.state]..' at '..(p.space_location and p.space_location.name or '-')..' speed '..p.speed..' dist '..tostring(p.distance)..' weight '..p.weight..' paused '..tostring(p.paused)}
for _,t in pairs(p.surface.find_entities_filtered{type='thruster'}) do local a=t.get_fluid(1) local b=t.get_fluid(2) o[#o+1]='thruster '..(a and a.name..math.floor(a.amount) or '-')..' '..(b and b.name..math.floor(b.amount) or '-') end
local sch=p.get_schedule() o[#o+1]='stop '..sch.current for i,r in pairs(sch.get_records()) do for j,c in pairs(r.wait_conditions or {}) do o[#o+1]=r.station..' '..c.type..' '..(c.condition and serpent.line(c.condition) or '') end end
local pt=p.hub.get_logistic_point() for _,q in pairs(pt or {}) do local m={} for _,f in pairs(q.filters or {}) do local h=p.hub.get_item_count(f.name) if h<f.count then m[#m+1]=f.name..' '..h..'/'..f.count end end o[#o+1]='lacks '..table.concat(m,', ') end
local g={} for _,e in pairs(p.surface.find_entities_filtered{type={'entity-ghost','tile-ghost'}}) do g[e.ghost_name]=(g[e.ghost_name] or 0)+1 end o[#o+1]='ghosts '..serpent.line(g)
rcon.print(table.concat(o,'\n')) end end
