-- a platform's floor ordered twice is ordered once; floor above y=YMIN taken back (collectors' mouths). ARGS x SURFACE YMIN
local w=ARGS.words local s=game.surfaces[w[2]] local ymin=tonumber(w[3] or -9) local seen={} local n=0
for _,e in pairs(s.find_entities_filtered{type="tile-ghost"}) do local q=e.position.x..","..e.position.y if seen[q] or e.position.y<ymin then e.destroy() n=n+1 else seen[q]=true end end
rcon.print("taken back "..n)
