local s=game.surfaces.nauvis local o={}
for _,r in pairs(s.find_entities_filtered{name='nuclear-reactor'}) do
 o[#o+1]=serpent.line{p=r.position,t=r.temperature,fuel=r.burner.inventory.get_contents(),spent=r.burner.burnt_result_inventory.get_contents(),left=r.burner.remaining_burning_fuel,st=r.status}
 for _,e in pairs(s.find_entities_filtered{area={{r.position.x-6,r.position.y-6},{r.position.x+6,r.position.y+6}},type={'inserter','container','logistic-container'}}) do
  local h=e.type=='inserter' and e.held_stack.valid_for_read and e.held_stack.name or ''
  o[#o+1]=e.name..' '..e.position.x..','..e.position.y..' st='..tostring(e.status)..' '..h end end
for _,n in pairs{'steam-engine','steam-turbine','solar-panel'} do o[#o+1]=n..' '..#s.find_entities_filtered{name=n} end
local st=s.find_entities_filtered{type='generator'} local a=0 for _,g in pairs(st) do a=a+g.energy_generated_last_tick*60/1e6 end o[#o+1]='generators MW '..a
rcon.print(table.concat(o,'\n'))
