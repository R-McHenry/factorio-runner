-- Fulgora's void recyclers ask for what lies most over its mark, so that the stores never fill and scrap keeps moving (called with the captain)
local s=game.surfaces.fulgora local f=game.forces.player local net=s.find_logistic_network_by_position({-46,-100},'player')
local keep={['processing-unit']=2500,['stone']=2500,['battery']=2000,['electronic-circuit']=2000,['copper-plate']=4000,['steel-plate']=2500,['copper-cable']=1000,['iron-plate']=2000,['low-density-structure']=2000,['iron-gear-wheel']=1000,['advanced-circuit']=2500,['concrete']=1500,['solid-fuel']=1500,['stone-brick']=2500,['plastic-bar']=2500,['ice']=1500,['iron-ore']=500,['pipe']=1000}
local over={} for k,n in pairs(keep) do local c=net.get_item_count(k) if c>n then over[#over+1]={k,c/n} end end table.sort(over,function(a,b) return a[2]>b[2] end)
local V={} for _,r in pairs(s.find_entities_filtered{name='recycler',force='player'}) do
 local c=s.find_entities_filtered{name='requester-chest',area={{r.position.x-2,r.position.y+1.5},{r.position.x+2,r.position.y+4}}}[1]
 if c then local p=c.get_logistic_point(defines.logistic_member_index.logistic_container) local x=p.sections[1] local scrap=false for i=1,x.filters_count do local q=x.filters[i] if q and q.value and q.value.name=='scrap' then scrap=true end end
  if not scrap and r.position.y>-115 then V[#V+1]={r=r,c=c,x=x} end end end
local o='' for i,v in ipairs(V) do local w=over[i] or (#over>0 and over[(i-1)%#over+1]) or nil
 for _,h in pairs(s.find_entities_filtered{type='inserter',area={{v.c.position.x-.6,v.c.position.y-1.6},{v.c.position.x+.6,v.c.position.y-.4}}}) do local b=h.get_or_create_control_behavior() b.connect_to_logistic_network=false end
 for j=v.x.filters_count,1,-1 do v.x.clear_slot(j) end if w then v.x.set_slot(1,{value={type='item',name=w[1],quality='normal',comparator='='},min=200}) o=o..w[1]..' ' end end
rcon.print('voids '..#V..': '..o)
