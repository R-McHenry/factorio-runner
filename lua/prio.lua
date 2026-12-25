-- A player's hand on a splitter: which way goes first.   prio.lua at=X,Y out=left|right|none [in=left|right|none]
local kv=ARGS.kv local X,Y=kv.at:match("(-?%d+),(-?%d+)") local e=game.surfaces.nauvis.find_entities_filtered{type="splitter",area={{X-.2,Y-.2},{X+1.2,Y+1.2}}}[1]
if not e then rcon.print("no splitter at "..kv.at) return end if kv.out then e.splitter_output_priority=kv.out end if kv["in"] then e.splitter_input_priority=kv["in"] end
rcon.print("splitter "..e.position.x..","..e.position.y.." out "..e.splitter_output_priority.." in "..e.splitter_input_priority)
