from s22_walls import *
import time
r=Run(log=False); steel_out(r, True)
S=Sheet2()
for x in (111,112,113,114): S.tile("steel-chest",x,35)
r.decon(111,35,114,35,["steel-chest"]); r.decon(120,35,120,35,["steel-chest"])
for i in range(40):
    time.sleep(1)
    if r.stock("coal")>200: stoke(r)
    if r.lua("rcon.print(game.surfaces.nauvis.count_entities_filtered{name='steel-chest',area={{111,35},{121,36}}})")<="4" and i>12: break
S.tile("steel-chest",120,35); r.lay(S,"the chests again"); r.say("coal", r.stock("coal")); iron_in(r); stoke(r)
