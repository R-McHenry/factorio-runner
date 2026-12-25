from s21_fire import *
r=Run(log=False)
for i in ("spidertron","laser-turret","flamethrower-turret","tank","nuclear-reactor","stone-wall","uranium-rounds-magazine"):
    try: print(i, r.recipe(i))
    except Exception as e: print(i,repr(e)[:100])
print(r.lua("""local f=game.forces.player local o={} for n,t in pairs(f.technologies) do if not t.researched then local ok=true for _,p in pairs(t.prerequisites) do if not p.researched then ok=false end end if ok then local i={} for _,x in pairs(t.research_unit_ingredients) do i[#i+1]=x.name:sub(1,5) end o[#o+1]=n..':'..t.research_unit_count..':'..table.concat(i,'+') end end end
o[#o+1]='\\nfish '..game.surfaces.nauvis.count_entities_filtered{type='fish'}..' recipe spider '..tostring(f.recipes['spidertron'].enabled)..' evo '..f.get_evolution_factor and '' or '' rcon.print(table.concat(o,' '))"""))
