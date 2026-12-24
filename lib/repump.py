"""The ring's pumps taken up and set down again: at 63 h they stood with a full pipe before them, power and room behind, and moved nothing."""
from cluster import *; from g import *
g=main()
W="""local s=game.surfaces.nauvis local function full(e,w) for _,c in pairs(e.get_fluid_box_pipe_connections(1)) do if c.flow_direction==w then local q=s.find_entities_filtered{position=c.target_position,name={'pipe','pipe-to-ground'}}[1] if not q then return .4 end local a=q.get_fluid_segment_fluid(1) return (a and a.amount or 0)/q.get_fluid_segment_capacity(1) end end return .4 end local P={{405,-99.5,4},{626.5,180,8},{329,404.5,12}} """
o=g.lua(W+"for _,p in pairs(P) do local e=s.find_entities_filtered{name='pump',position={p[1],p[2]}}[1] if e and e.pumped_last_tick==0 and full(e,'input')>.5 and full(e,'output')<.2 then rcon.print('asleep '..p[1]) e.order_deconstruction('player') end end rcon.print(' ')").strip(); print(o or 'pumps ok')
if o: run(g,.7)
for i in range(3 if o else 0):
    print(g.lua(W+"for _,p in pairs(P) do local e=s.find_entities_filtered{name='pump',position={p[1],p[2]}}[1] if not e then if s.count_entities_filtered{name='entity-ghost',position={p[1],p[2]}}==0 then s.create_entity{name='entity-ghost',inner_name='pump',position={p[1],p[2]},direction=p[3],force='player'} end rcon.print('asked '..p[1]) else rcon.print(p[1]..' pumped '..e.pumped_last_tick..' '..serpent.line(e.get_fluid_contents())) end end")); run(g,.5)
