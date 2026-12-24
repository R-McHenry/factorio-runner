"""For a while only rails, signals and stops are built: every other ghost is dropped (repair lays them again), north ones too."""
from cluster import *; from g import *
g=main(); print(g.lua("""local n,k=0,0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='entity-ghost'}) do local t=e.ghost_type if (t:find('rail') or t=='train-stop') and e.position.y>-97 then k=k+1 else e.destroy() n=n+1 end end rcon.print('dropped '..n..' kept '..k)"""))
