"""free bench: does the oil organ run? (things created by script, research given)"""
from run import *
from seed import Part
from oil import oil
g = G("b5", fresh=True)
g.lua("game.forces.player.research_all_technologies() rcon.print(1)")
c = oil(Part("oil"))
print(g.lay(encode(c.page("oil")), 0, 0, ghosts=False), c.bill())
print(g.lua("""local S=game.surfaces.nauvis local e=S.create_entity{name='electric-energy-interface',position={21,-8},force='player'}
 local p=S.create_entity{name='infinity-pipe',position={-7.5,-24.5},force='player'} p.set_infinity_pipe_filter{name='water',percentage=1}
 S.find_entity('requester-chest',{24.5,-22.5}).insert{name='coal',count=50}
 local a=S.create_entity{name='medium-electric-pole',position={18.5,-8.5},force='player'} rcon.print(tostring(e)..tostring(p)..tostring(a))"""))
g.run(3)
