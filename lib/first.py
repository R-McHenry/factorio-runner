"""Defence before everything: every ghost that is not a turret, pipe, pole, port or rail is dropped (`step.py repair` lays them again)."""
from cluster import *; from g import *
g=main()
print(g.lua("""local s=game.surfaces.nauvis local K={['gun-turret']=1,['flamethrower-turret']=1,pipe=1,['pipe-to-ground']=1,['medium-electric-pole']=1,['big-electric-pole']=1,roboport=1,['train-stop']=1,['locomotive']=1,['cargo-wagon']=1,['laser-turret']=1} local n,k=0,0
for _,e in pairs(s.find_entities_filtered{type='entity-ghost'}) do if K[e.ghost_name] or (e.ghost_type:find('rail')) then k=k+1 else e.destroy() n=n+1 end end rcon.print('dropped '..n..' kept '..k)
rcon.print('evolution '..game.forces.enemy.get_evolution_factor(s))
local c={} for _,u in pairs(s.find_entities_filtered{force='enemy',type='unit'}) do c[u.name]=(c[u.name] or 0)+1 end rcon.print(serpent.line(c))
local p=s.find_entities_filtered{name='flamethrower-turret'} local f=0 for _,t in pairs(p) do local q=t.fluidbox[1] if q then f=f+1 end end rcon.print('flame '..#p..' with oil '..f)
rcon.print(serpent.line(game.forces.player.get_kill_count_statistics and 1))"""))
