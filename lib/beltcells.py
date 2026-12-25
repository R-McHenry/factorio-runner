"""One cell of the robot-fed works set to another product: beltcells.py OLD NEW ITEM=N ...   (first machine found with recipe OLD, x 376-425, y 30-90)
Used in the real game (and once, seven cells of s54 electric-furnace -> productivity-module at 82 h): speed-module -> fast-transport-belt iron-gear-wheel=200 transport-belt=60 (three times), later all five of them -> productivity-module advanced-circuit=20 electronic-circuit=20."""
from cluster import *; from g import *; import mall,sys
m=g.lua("local s=game.surfaces.nauvis for _,e in pairs(s.find_entities_filtered{type='assembling-machine',area={{376,30},{425,90}}}) do local r=e.get_recipe() if r and r.name=='%s' then rcon.print(math.floor(e.position.x)..' '..math.floor(e.position.y)) break end end"%sys.argv[1]).split()
x,y=map(int,m[:2]); print(recipe(g,x,y,sys.argv[2])); mall.request(g,(x-3,y),dict((a.split('=')[0],int(a.split('=')[1])) for a in sys.argv[3:]))
