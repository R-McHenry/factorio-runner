local o={} local S=game.surfaces.nauvis local c={}
for _,e in pairs(S.find_entities_filtered{force='player'}) do local t=e.type
 for i=1,(t:find('belt') or t=='splitter') and e.get_max_transport_line_index() or 0 do local n=e.get_transport_line(i).get_item_count('processing-unit') if n>0 then c['belt']=(c['belt'] or 0)+n end end
 if t=='logistic-container' or t=='container' or t=='assembling-machine' then for i=1,e.get_max_inventory_index() do local v=e.get_inventory(i) if v then local n=v.get_item_count('processing-unit') if n>0 then o[#o+1]=e.name..' '..e.position.x..','..e.position.y..' '..n end end end end end
o[#o+1]='belt '..(c.belt or 0)
for _,p in pairs(S.find_entities_filtered{type='roboport',force='player'}) do o[#o+1]=p.position.x..','..p.position.y..' net '..p.logistic_network.network_id end
local st=game.forces.player.get_item_production_statistics('nauvis') o[#o+1]='used '..st.get_output_count('processing-unit')
rcon.print(table.concat(o,'\n'))
