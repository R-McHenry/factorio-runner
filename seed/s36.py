"""What the spidertron's turrets and stray poles left on the rails is taken out."""
from g import *; from cluster import *; g=main()
print(g.lua("local s=game.surfaces.nauvis for _,p in pairs{{427,156},{427,158},{402.5,194.5},{429,253},{426,324}} do for _,e in pairs(s.find_entities_filtered{position=p,radius=.7,name={'gun-turret','medium-electric-pole','big-electric-pole'}}) do rcon.print(e.name..tostring(e.order_deconstruction('player'))) end end"))
run(g,1,stop=False)
print(decon(g,229,27,229,27)); run(g,1,stop=False)
L=Layout(); L.add('curved-rail-a',229,30,2); 
print(L.paste(g)); run(g,.5,stop=False)
