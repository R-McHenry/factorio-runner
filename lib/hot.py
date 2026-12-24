"""where the foes are near the city (cells of 40) and where parts were lost (ghosts not on rails)"""
from g import *; g=main()
print(g.lua("""local s=game.surfaces.nauvis local T,G,N,K={},{},{},{} local function k(p) return math.floor(p.x/40)*40 ..','..math.floor(p.y/40)*40 end
for _,v in pairs(s.find_entities_filtered{force='enemy',type='unit',area={{-250,-350},{850,700}}}) do local q=k(v.position) T[q]=(T[q] or 0)+1 end
for _,v in pairs(s.find_entities_filtered{force='enemy',type={'unit-spawner','turret'}}) do local q=k(v.position) N[q]=(N[q] or 0)+1 end
for _,v in pairs(s.find_entities_filtered{type='entity-ghost'}) do if not v.ghost_name:find('rail') then local q=k(v.position) G[q]=(G[q] or 0)+1 end end
for _,v in pairs(s.find_entities_filtered{name='gun-turret',force='player'}) do local q=k(v.position) K[q]=(K[q] or 0)+1 end
rcon.print('units '..serpent.line(T)) rcon.print('nests '..serpent.line(N)) rcon.print('ghosts '..serpent.line(G)) rcon.print('turrets '..serpent.line(K))"""))
