-- safe.lua N R: ghosts and fetching orders with more than N enemy units within R tiles are cancelled, so that no robot flies into a raid (suploop.sh lays the regions again)
local s=game.surfaces.nauvis local N,R=tonumber(ARGS.words[1]),tonumber(ARGS.words[2]) local seen={} local g=0 local where={}
for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","item-request-proxy"}}) do local k=math.floor(e.position.x/16)..","..math.floor(e.position.y/16) if seen[k]==nil then seen[k]=s.count_entities_filtered{force="enemy",type="unit",position=e.position,radius=R}>N if seen[k] then where[#where+1]=math.floor(e.position.x)..","..math.floor(e.position.y) end end
 if seen[k] and not (e.type=="entity-ghost" and e.ghost_type=="electric-pole") then e.destroy() g=g+1 end end
if g>0 then rcon.print("off "..g.." at "..table.concat(where," ",1,math.min(#where,6))) end
