-- BENCH ONLY (never in the real run): everything researched, Fulgora made and charted, all ghosts there stood up free, a free power source with `power=x,y`
local f=game.forces.player local s=game.planets.fulgora.surface or game.planets.fulgora.create_surface()
if ARGS.words[1]=="start" then f.research_all_technologies() for x=-7,2 do for y=-7,2 do s.request_to_generate_chunks({x*32+16,y*32+16},0) end end s.force_generate_chunk_requests() f.chart(s,{{-200,-200},{80,80}}) rcon.print("ready") return end
for _,e in pairs(s.find_entities_filtered{type={"simple-entity","lightning-attractor"},area={{-75,-132},{-15,-66}}}) do if e.name:find("ruin") or e.type=="simple-entity" then e.destroy() end end
local n,bad=0,{} for r=1,3 do for _,g in pairs(s.find_entities_filtered{name="entity-ghost"}) do local nm,p=g.ghost_name,g.position local _,e=g.revive() if e then n=n+1 elseif r==3 then bad[#bad+1]=nm.." "..p.x..","..p.y end end end
if ARGS.kv.power then local x,y=ARGS.kv.power:match("([^,]+),([^,]+)") local e=s.create_entity{name="electric-energy-interface",position={tonumber(x),tonumber(y)},force="player"} end
rcon.print(n.." stood up; not: "..table.concat(bad," "):sub(1,600))
