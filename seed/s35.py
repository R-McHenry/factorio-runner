"""The water main jumps both tracks (street and siding) at once; single rails that something stood on are laid again."""
from cluster import *; from g import *
g=main(); print(decon(g,133,-48,146,-48,['pipe-to-ground']))
Q=[(435,-95),(437,-95),(429,231),(429,233),(555,93),(563,93),(229,133),(229,141)]
for x,y in Q: print(x,y,g.lua(f"for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{area={{{{{x-.9},{y-.9}}},{{{x+.9},{y+.9}}}}}}}) do rcon.print(e.name..' '..e.position.x..','..e.position.y) end").replace('\n','; '))
run(g,1); L=Layout()
for a,b in ((133,143),): L.at('pipe-to-ground',a,-48,d=W); L.at('pipe-to-ground',b,-48,d=E)
L.at('pipe-to-ground',144,-48,d=W)      # links straight to the end at 150; the joint at 146 went out on 24 Dec after it had cut the water off
L.at('straight-rail',140,-48,2,2)
for x,y in Q: L.at('straight-rail',x-1,y-1,2,2,d=0 if y not in (-95,93) else E)
print(L.paste(g)); run(g,2); print(ghosts(g))
# the seed's six circuit makers make gears now (the city sends circuits): their hands watch gears
print(g.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='inserter',area={{-23,-25},{-1,-21}}}) do local c=e.get_control_behavior() if c and c.connect_to_logistic_network then c.logistic_condition={comparator='<',first_signal={type='item',name='iron-gear-wheel'},constant=2500} n=n+1 end end rcon.print(n)"))
for x in (-20,-17,-14,-11,-8,-5): print(recipe(g,x,-27,'iron-gear-wheel',2500))
