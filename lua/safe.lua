-- safe.lua N R: a ghost with more than N enemy units within R tiles is given to the neutral force, so that no robot of ours flies into the raid, and given back, all its settings and wires with it, when they are gone; fetching orders there are cancelled
local s=game.surfaces.nauvis local N,R=tonumber(ARGS.words[1]),tonumber(ARGS.words[2]) local seen={} local a,b,c=0,0,0
local function bad(p) local k=math.floor(p.x/16)..","..math.floor(p.y/16) if seen[k]==nil then seen[k]=s.count_entities_filtered{force="enemy",type="unit",position=p,radius=R}>N end return seen[k] end
for _,e in pairs(s.find_entities_filtered{type="item-request-proxy",force="player"}) do if bad(e.position) then e.destroy() c=c+1 end end
for _,e in pairs(s.find_entities_filtered{type="entity-ghost"}) do local d=bad(e.position) if d and e.force.name=="player" then e.force="neutral" a=a+1 elseif not d and e.force.name=="neutral" then e.force="player" b=b+1 end end
if a+b+c>0 then rcon.print("held "..a..", given back "..b..", orders off "..c) end
