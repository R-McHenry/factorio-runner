-- more items asked for by a chest, beside what it asks already: surface= x= y= ITEM=N ...
local e=game.surfaces[ARGS.kv.surface or 'nauvis'].find_entities_filtered{name={'requester-chest','cargo-landing-pad'},position={tonumber(ARGS.kv.x)+.5,tonumber(ARGS.kv.y)+.5},radius=1}[1]
local p=e.get_logistic_point(defines.logistic_member_index.logistic_container) local x=p.sections[1]
for k,v in pairs(ARGS.kv) do if prototypes.item[k] then local at for i=1,x.filters_count do local f=x.filters[i] if f and f.value and f.value.name==k then at=i end end x.set_slot(at or x.filters_count+1,{value={type='item',name=k,quality='normal',comparator='='},min=tonumber(v)}) end end
local o='' for _,f in pairs(p.filters) do o=o..f.name..' '..f.count..', ' end rcon.print(o)
