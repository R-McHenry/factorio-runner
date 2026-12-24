-- bench only: free ground on a planet: everything of ours there taken away, technologies known, chunks made. ARGS on=PLANET x= y= r=
local k,F=ARGS.kv,game.forces.player local s=game.surfaces[k.on] or game.planets[k.on].create_surface() local x,y,r=tonumber(k.x),tonumber(k.y),tonumber(k.r or 100)
F.research_all_technologies() for n,t in pairs(F.technologies) do if n:find("productivity") or n:find("mining%-prod") then t.researched=false end end
s.request_to_generate_chunks({x,y},math.ceil(r/32)) s.force_generate_chunk_requests()
for _,e in pairs(s.find_entities_filtered{force="player"}) do e.destroy() end for _,e in pairs(s.find_entities_filtered{force="enemy",position={x,y},radius=r}) do e.destroy() end F.chart(s,{{x-r,y-r},{x+r,y+r}}) rcon.print("ready")
