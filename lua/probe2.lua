for _,p in pairs(game.forces.player.platforms) do local s=p.surface local k=ARGS.kv.do_
if k=="clear" then for _,g in pairs(s.find_entities_filtered{name={"tile-ghost","entity-ghost"}}) do g.destroy() end end
if k=="tiles" then for _,q in pairs{{-2,7},{-4,9},{-4,10},{-4,11}} do s.create_entity{name="tile-ghost",inner_name="space-platform-foundation",position={q[1]+.5,q[2]+.5},force="player"} end end
if k=="far" then for _,q in pairs{{-9,1},{8,1},{9,-1}} do s.create_entity{name="tile-ghost",inner_name="space-platform-foundation",position={q[1]+.5,q[2]+.5},force="player"} end end
local r=k.." " for _,q in pairs{{-2,7},{-4,9},{-4,10},{-4,11},{-9,1},{8,1},{9,-1}} do r=r..q[1]..","..q[2].."="..s.get_tile(q[1],q[2]).name:sub(1,5).."/"..s.count_entities_filtered{name="tile-ghost",position={q[1]+.5,q[2]+.5}}.." " end
rcon.print(r.." found "..p.hub.get_item_count("space-platform-foundation").." ghosts "..s.count_entities_filtered{name={"tile-ghost","entity-ghost"}}.." schedule "..serpent.line(p.schedule)) end
