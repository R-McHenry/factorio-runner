"""Furnaces plenty, rails short: the eight cells turned by morefurn.py make rails, and all but one of the brick crosses stop asking for stone."""
from cluster import *; from g import *; import mall, sys
g=main()
m=[l.split() for l in g.lua("local s=game.surfaces.nauvis local n=0 for _,e in pairs(s.find_entities_filtered{type='assembling-machine',area={{336,30},{377,90}}}) do local r=e.get_recipe() if r and r.name=='electric-furnace' and n<10 then n=n+1 rcon.print(math.floor(e.position.x)..' '..math.floor(e.position.y)) end end").split('\n') if l.strip()]
for x,y in m: x,y=int(x),int(y); recipe(g,x,y,'rail'); mall.request(g,(x-3,y),{'stone':60,'steel-plate':60,'iron-stick':60})
print(len(m),'rail cells')
print(g.lua("local s=game.surfaces.nauvis local n=0 for _,c in pairs(s.find_entities_filtered{name='requester-chest',area={{376,30},{430,92}}}) do local p=c.get_requester_point().get_section(1) local f=p and p.filters[1] if f and f.value and f.value.name=='stone' then n=n+1 if n>1 then p.set_slot(1,{value={type='item',name='stone',quality='normal',comparator='='},min=0}) end end end rcon.print(n..' crosses')"))
# balance after a round: five cells back on furnaces, every cross on again (stone had grown to 9,000)
if 'balance' in sys.argv:
    for x,y in m[:5]: x,y=int(x),int(y); recipe(g,x,y,'electric-furnace'); mall.request(g,(x-3,y),{'steel-plate':40,'advanced-circuit':20,'stone-brick':40})
    print(g.lua("local s=game.surfaces.nauvis local n=0 for _,c in pairs(s.find_entities_filtered{name='requester-chest',area={{376,30},{430,92}}}) do local p=c.get_requester_point().get_section(1) local f=p and p.filters[1] if f and f.value and f.value.name=='stone' then n=n+1 p.set_slot(1,{value={type='item',name='stone',quality='normal',comparator='='},min=200}) end end rcon.print(n..' crosses on')"))
