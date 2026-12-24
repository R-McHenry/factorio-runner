-- BENCH ONLY (free): a study known up to a level. ARGS NAME LEVEL
local f=game.forces.player for i=1,tonumber(ARGS.words[2]) do local t=f.technologies[ARGS.words[1]..'-'..i] if t then t.researched=true end end rcon.print(ARGS.words[1]..' '..ARGS.words[2])
