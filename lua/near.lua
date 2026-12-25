-- What stands in a box, and what of a few goods lies in the net.   near.lua box=x0,y0,x1,y1
local s=game.surfaces.nauvis local a,b,c,d=ARGS.kv.box:match("([^,]+),([^,]+),([^,]+),([^,]+)") for _,e in pairs(s.find_entities_filtered{area={{a,b},{c,d}}}) do rcon.print("B "..e.name.." "..e.position.x..","..e.position.y.." "..tostring(e.direction)) end
local n=s.find_logistic_network_by_position({-13,0},"player") rcon.print("B net "..serpent.line(n.get_contents()):gsub(', quality = "normal"',''))
