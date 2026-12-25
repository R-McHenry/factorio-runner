from s21_fire import *
r=Run(log=False)
print(r.lua("""local e=game.surfaces.nauvis.find_entities_filtered{name='requester-chest',position={78.5,-8.5},radius=.4}[1] local p=e.get_requester_point() p.trash_not_requested=true local o={} for i,S in pairs(p.sections) do for k,f in pairs(S.filters) do if f.value then o[#o+1]=i..'.'..k..f.value.name..f.min if f.value.name=='steel-plate' then S.set_slot(k,{value=f.value,min=10}) end end end end rcon.print(table.concat(o,' '))"""))
for x in STEEL: r.carry(x,0,"iron-plate",40)
r.say("asked")
