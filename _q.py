from s17_order import *
import guard
r=Run(log=False); r.load("s19c"); S=town4.district()[0]; k=lost(r,S)
print(len(k), [q for q in k if q[0] not in("gun-turret",)][:60])
g=guard.SITES
print(r.lua("""local o={} local S=game.surfaces.nauvis for _,e in pairs(S.find_entities_filtered{type='unit-spawner',force='enemy',area={{340,-220},{600,120}}}) do o[#o+1]=math.floor(e.position.x)..','..math.floor(e.position.y) end rcon.print(table.concat(o,' '))"""))
