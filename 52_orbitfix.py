"""Step 52: the science platform's hub was full (51 chunks in 59 slots), so the crusher's hand could not put ice down and space packs stopped at 123h.
Chunk limits 60 -> 15 of each; the 25 spare floor tiles are laid, which frees the slot the ice needs."""
import sys; sys.path.insert(0, 'challenge/lib')
from space import *
if __name__ == "__main__":
    g = Game(sys.argv[1])
    print(g.lua("""for _,p in pairs(F.platforms) do if p.name=='Orbit' then local s=p.surface
for _,e in pairs(s.find_entities_filtered{type='decider-combinator'}) do local c=e.get_control_behavior() local q=c.parameters local ch=false for _,k in pairs(q.conditions) do if k.comparator=='<' and k.constant==60 then k.constant=15 ch=true end end if ch then c.parameters=q rcon.print('limit '..e.position.x) end end
local left=p.hub.get_inventory(1).get_item_count('space-platform-foundation') local box={x0=1e9,y0=1e9,x1=-1e9,y1=-1e9} for _,t in pairs(s.find_tiles_filtered{name='space-platform-foundation'}) do box.x1=math.max(box.x1,t.position.x) end
local n=0 for x=box.x1+1,box.x1+6 do for y=-6,6 do if n<left and s.get_tile(x-1,y).name=='space-platform-foundation' or (n<left and x>box.x1+1 and y>=-1 and y<=2) then if s.create_entity{name='tile-ghost',inner_name='space-platform-foundation',position={x,y},force=F} then n=n+1 end end end end rcon.print('floor ordered '..n) end end"""))
    from base import spid
    print(spid(g, "drop", "platform=Orbit", "x=26", "y=14", "spiders=0", "carbonic-asteroid-chunk=30", "inserter=14"))      # the hub window's drop: the full hub let nothing move, so the crusher could not even empty itself
    g.run(60); print(spid(g, "empty", "x=26", "y=14", "radius=10"))
    print(g.lua("local n=0 for _,e in pairs(S.find_entities_filtered{name='cargo-pod-container'}) do e.order_deconstruction(F) n=n+1 end rcon.print('pods '..n)"))
