"""The fire line: how far the crude has come, what is missing on the way."""
from cluster import *; from g import *
g=main()
print(g.lua("""local s=game.surfaces.nauvis local o={} for _,p in pairs{{16,-12},{17,-12},{18,-12},{50,-12},{50,100},{118,100},{118,404},{626,404}} do local e=s.find_entities_filtered{position={p[1]+.5,p[2]+.5},name={'pipe','pipe-to-ground','entity-ghost'}}[1] o[#o+1]=p[1]..','..p[2]..' '..(e and (e.name..' '..(e.name~='entity-ghost' and serpent.line(e.get_fluid_contents()) or '')) or 'none') end rcon.print(table.concat(o,'\\n'))
"""))
print(g.lua("""local s=game.surfaces.nauvis local o='' for _,e in pairs(s.find_entities_filtered{name='entity-ghost',ghost_name={'pipe','pipe-to-ground'}}) do o=o..e.position.x..','..e.position.y..' ' end rcon.print(o)"""))
