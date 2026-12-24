-- BENCH ONLY: Vulcanus's ground, ghosts built free, chests filled. ARGS: make | build | fill
local F=game.forces.player
if ARGS.words[1]=="make" then F.research_all_technologies() local s=game.surfaces.vulcanus or game.planets.vulcanus.create_surface() for x=1,6 do for y=-3,3 do s.request_to_generate_chunks({x*32+16,y*32+16},0) end end s.force_generate_chunk_requests() F.chart(s,{{40,-110},{220,120}}) rcon.print("made") return end
local s=game.surfaces.vulcanus
if ARGS.words[1]=="build" then local n,k=0,0 for _,e in pairs(s.find_entities_filtered{name="entity-ghost"}) do local a=e.revive() if a then n=n+1 else k=k+1 end end for _,r in pairs(s.find_entities_filtered{to_be_deconstructed=true}) do r.destroy() end for _,e in pairs(s.find_entities_filtered{name="entity-ghost"}) do rcon.print("refused "..e.ghost_name.." "..e.position.x..","..e.position.y) end rcon.print("built "..n.." refused "..k) return end
local function put(x,y,t) local e=s.find_entities_filtered{position={x+.5,y+.5},type={"container","mining-drill"}}[1] for n,c in pairs(t) do rcon.print(e and (n.." "..e.insert{name=n,count=c}) or "no chest") end end
put(153,45,{["tungsten-ore"]=200,carbon=100}) put(147,45,{["steel-plate"]=100,["electronic-circuit"]=60,["refined-concrete"]=40}) put(135,45,{["lubricant-barrel"]=2})
