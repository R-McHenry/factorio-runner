"""swap.py X,Y NAME: what stands on that cell is taken up by robots and NAME is asked for in its place (a second call lays the ghost once the cell is bare)"""
from cluster import *; from g import *; import sys
g=main(); x,y=map(int,sys.argv[1].split(',')); n=sys.argv[2]
print(g.lua(f"""local s=game.surfaces.nauvis local e=s.find_entities_filtered{{position={{{x}+.5,{y}+.5}},force='player'}}[1] if e and e.name~='{n}' and e.name~='entity-ghost' then e.order_deconstruction('player') rcon.print('taking up '..e.name) end
local g=s.create_entity{{name='entity-ghost',inner_name='{n}',position={{{x}+.5,{y}+.5}},force='player'}} rcon.print(g and 'ghost' or 'no ghost')"""))
