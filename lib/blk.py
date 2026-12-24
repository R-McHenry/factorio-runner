"""what the machines of one block do: python challenge/lib/blk.py i j"""
from g import *; import sys
def blk(g,i,j): return g.lua("""local s=game.surfaces.nauvis local N={} for k,v in pairs(defines.entity_status) do N[v]=k end local X,Y=%d,%d local c={}
for _,e in pairs(s.find_entities_filtered{force='player',type={'furnace','assembling-machine','inserter','lab','mining-drill','boiler','chemical-plant','oil-refinery','rocket-silo','beacon'},area={{X+3,Y+3},{X+93,Y+93}}}) do local r='' if e.type=='furnace' or e.type=='assembling-machine' then local q=e.get_recipe() r=q and ' '..q.name or '' end local k=e.name..r..' '..(N[e.status] or '?') c[k]=(c[k] or 0)+1 end
local o={} for k,v in pairs(c) do o[#o+1]=k..'='..v end table.sort(o) rcon.print(table.concat(o,' | '))
local L={} for _,e in pairs(s.find_entities_filtered{type='container',area={{X+3,Y+3},{X+93,Y+93}}}) do for _,q in pairs(e.get_inventory(1).get_contents()) do local side=(e.position.y<Y+20 and 'N') or (e.position.y>Y+76 and 'S') or (e.position.x<X+20 and 'W') or 'E' L[side..' '..q.name]=(L[side..' '..q.name] or 0)+q.count end end rcon.print('chests '..serpent.line(L)..' ghosts '..s.count_entities_filtered{name='entity-ghost',area={{X,Y},{X+96,Y+96}}})"""%(137+96*i,-95+96*j)).strip()
if __name__=='__main__': g=main(); a=list(map(int,sys.argv[1:])); [print(a[k],a[k+1],blk(g,a[k],a[k+1])) for k in range(0,len(a),2)]
