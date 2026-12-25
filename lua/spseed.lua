local s=game.surfaces.gleba local e=s.find_entities_filtered{name='spidertron'}[1]
for _,c in pairs(s.find_entities_filtered{name='requester-chest',area={{91,3},{93,4}}}) do rcon.print('decon '..tostring(c.order_deconstruction('player'))) end
local lp=e.get_logistic_point(defines.logistic_member_index.spidertron_requester) or e.get_logistic_point(0) if not lp then rcon.print('no point') return end
for i,sec in pairs(lp.sections) do rcon.print('sec '..i..' '..serpent.line(sec.filters)) end
