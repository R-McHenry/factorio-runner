-- ARGS on=SURFACE: every inserter: where, status, what it holds, its filters; furnaces and assemblers: contents
local s=game.surfaces[ARGS.kv.on] local ES={} for k,v in pairs(defines.entity_status) do ES[v]=k end
for _,i in pairs(s.find_entities_filtered{type='inserter'}) do local f={} if i.use_filters then for n=1,i.filter_slot_count do local g=i.get_filter(n) if g then f[#f+1]=type(g)=='table' and g.name or g end end end
 rcon.print(i.name..' '..i.position.x..','..i.position.y..' '..tostring(ES[i.status])..' holds '..(i.held_stack.valid_for_read and i.held_stack.name or '-')..' ['..table.concat(f,' ')..'] from '..(i.pickup_target and i.pickup_target.name or '?')..' to '..(i.drop_target and i.drop_target.name or '?')) end
