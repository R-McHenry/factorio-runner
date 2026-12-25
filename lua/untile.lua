-- floor in the collectors' mouths marked for the hub to take up (a player's deconstruct). ARGS PLATFORM-SURFACE Y
local s=game.surfaces[ARGS.words[1]] local y=tonumber(ARGS.words[2]) local n=0 for _,t in pairs(s.find_tiles_filtered{name="space-platform-foundation",area={{-40,y},{20,y+1}}}) do if t.order_deconstruction("player") then n=n+1 end end rcon.print("marked "..n)
