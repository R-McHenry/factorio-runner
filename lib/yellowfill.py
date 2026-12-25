"""Red belts, undergrounds and splitters lost with none in stock are laid yellow for now (marked red again by redbelt.py when there is stock)."""
from g import *
g=main()
print(g.lua("""local s=game.surfaces.nauvis local n=0 local have={} for _,k in pairs{'fast-transport-belt','fast-underground-belt','fast-splitter'} do have[k]=0 for _,w in pairs(game.forces.player.logistic_networks.nauvis) do have[k]=have[k]+w.get_item_count(k) end end
for a,b in pairs{['fast-transport-belt']='transport-belt',['fast-underground-belt']='underground-belt',['fast-splitter']='splitter'} do for _,e in pairs(s.find_entities_filtered{name='entity-ghost',ghost_name=a}) do if have[a]>0 then have[a]=have[a]-1 else local p,d,t=e.position,e.direction,(a=='fast-underground-belt') and e.belt_to_ground_type or nil e.destroy() if s.create_entity{name='entity-ghost',inner_name=b,position=p,direction=d,type=t,force='player'} then n=n+1 end end end end rcon.print(n..' laid yellow')"""))
