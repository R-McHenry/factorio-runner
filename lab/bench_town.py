"""The town on a free bench: the scratch copy of the run's own map, everything built at once, trains given. Not the real run."""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from town1 import *
from railkit import train
g = Run(".game/scout", log=False)
S = whole()
xs = [k[1] for k in S.e]; ys = [k[2] for k in S.e]; A = f"{{{{{min(xs) - 5},{min(ys) - 5}}},{{{max(xs) + 5},{max(ys) + 5}}}}}"
print(g.lua(f"""local s=game.surfaces.nauvis game.forces.player.chart(s,{A}) game.forces.player.research_all_technologies() for _,e in pairs(s.find_entities_filtered{{area={A}}}) do if e.valid and (e.type=='tree' or e.type=='simple-entity' or (e.force.name=='player' and e.type~='character')) then e.destroy() end end rcon.print('clear')"""))
print(G.lay(g, S, "nauvis", True)); T = Sheet2()
for n in N["depot"]: train(T, n, fuel_n=30)
print(G.lay(g, T, "nauvis", True))
print(g.lua("""local s=game.surfaces.nauvis s.create_entity{name='electric-energy-interface',position={62,8},force='player'} s.create_entity{name='substation',position={58,9},force='player'}
for _,l in pairs(s.find_entities_filtered{name='locomotive'}) do l.train.manual_mode=false end
local a=s.find_entities_filtered{name='substation'}[1] local b=s.find_entities_filtered{name='big-electric-pole',position={57,6},radius=3}[1] a.get_wire_connector(5,true).connect_to(b.get_wire_connector(5,true)) local c=s.create_entity{name='substation',position={42,60},force='player'} s.create_entity{name='electric-energy-interface',position={42,63},force='player'} local m=s.find_entities_filtered{name='medium-electric-pole',position={43.5,56.5},radius=1}[1] c.get_wire_connector(5,true).connect_to(m.get_wire_connector(5,true)) rcon.print('power '..tostring(a.electric_network_id==b.electric_network_id))"""))
