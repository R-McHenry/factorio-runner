"""python lab/trace.py MINUTES: where enemy units are, home and near, minute by minute, and what was lost."""
import sys; sys.path.insert(0,"."); from run import *
r=Run(log=False)
for i in range(int(sys.argv[1])):
    print(r.clock(), r.lua("local c={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='enemy',type='unit',area={{-90,-125},{200,125}}}) do local k=math.floor(e.position.x/20)*20 ..','..math.floor(e.position.y/20)*20 c[k]=(c[k] or 0)+1 end local o={} for k,v in pairs(c) do if v>1 then o[#o+1]=k..':'..v end end local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] rcon.print(table.concat(o,' ')..' ghosts '..game.surfaces.nauvis.count_entities_filtered{name='entity-ghost',area={{-90,-125},{200,125}}}..' spider '..(v and math.floor(v.health)..'@'..math.floor(v.position.x)..','..math.floor(v.position.y) or 'dead'))")); time.sleep(float(sys.argv[2]) if len(sys.argv)>2 else 1.5)
