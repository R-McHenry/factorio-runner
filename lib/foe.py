"""where the enemy is and what was lost"""
from g import *
def foe(g): return g.lua("""local s=game.surfaces.nauvis local u={} for _,e in pairs(s.find_entities_filtered{force='enemy'}) do local k=e.type..' '..math.floor(e.position.x/30)*30 ..','..math.floor(e.position.y/30)*30 u[k]=(u[k] or 0)+1 end local t='' for k,v in pairs(u) do t=t..k..'='..v..'; ' end rcon.print(t)
local ks=game.forces.player.get_kill_count_statistics(s) local o='' for k,v in pairs(ks.output_counts) do o=o..k..'='..v..' ' end rcon.print('losses '..o) o='' for k,v in pairs(ks.input_counts) do o=o..k..'='..v..' ' end rcon.print('kills '..o)
rcon.print('evo '..game.forces.enemy.get_evolution_factor(s)..' tick '..game.tick)""").strip()
if __name__=='__main__': print(foe(main()))
