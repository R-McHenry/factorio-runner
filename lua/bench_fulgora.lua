-- BENCH ONLY (free): Fulgora with everything studied, the yard's stock given by hand
local f=game.forces.player for _,t in pairs(f.technologies) do if not t.researched and (t.name:find('fulgora') or t.name:find('holmium') or t.name=='recycling' or t.name:find('electromagnetic') or t.name=='construction-robotics' or t.name=='logistic-system' or t.name=='logistic-robotics') then t.research_recursive() end end
local s=game.surfaces.fulgora or game.planets.fulgora.create_surface() s.request_to_generate_chunks({-160,-60},5) s.force_generate_chunk_requests() f.chart(s,{{-300,-200},{0,80}})
rcon.print('ok')
