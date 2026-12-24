"""what stands in the pods' chests and hands: python tf/pods.py"""
from bp import *
print(lua("""for _,e in pairs(S.find_entities_filtered{name='requester-chest',force=F}) do local t={} for _,c in pairs(e.get_inventory(1).get_contents()) do t[#t+1]=c.name..'='..c.count end
 local q={} local pt=e.get_requester_point() for i=1,pt.sections_count do for _,f in pairs(pt.get_section(i).filters) do if f.value then q[#q+1]=f.value.name..'='..f.min end end end
 P(e.position.x,e.position.y,'has',table.concat(t,' '),'| asks',table.concat(q,' '))
 for _,i in pairs(S.find_entities_filtered{type='inserter',area={{e.position.x-1.6,e.position.y-1.6},{e.position.x+1.6,e.position.y+1.6}}}) do if i.held_stack.valid_for_read then P('     hand',i.position.x,i.position.y,i.held_stack.name) end end end"""))
