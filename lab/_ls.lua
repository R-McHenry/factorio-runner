local s=game.surfaces[1] rcon.print(serpent.line(storage and (function() local t={} for k in pairs(storage) do t[#t+1]=k end return t end)()))
local k=game.forces.player.get_kill_count_statistics(s) rcon.print(serpent.line({w=k.output_counts["cargo-wagon"],l=k.output_counts["locomotive"]}))
