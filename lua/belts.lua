-- what lies on the belts of a box, one line a belt: ARGS x0,y0,x1,y1 [item]
local w = ARGS.words local a = {} for n in w[1]:gsub("_","-"):gmatch("-?%d+") do a[#a+1] = tonumber(n) end
local D = {[0]="N",[4]="E",[8]="S",[12]="W"}
for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{area={{a[1],a[2]},{a[3]+1,a[4]+1}}, type={"transport-belt","underground-belt","splitter"}}) do
  local t = {} for i = 1, e.get_max_transport_line_index() do for _, c in pairs(e.get_transport_line(i).get_contents()) do t[#t+1] = i..":"..c.name.."="..c.count end end
  local s = table.concat(t, " ") if not w[2] or s:find(w[2], 1, true) then rcon.print(e.name:sub(1,3).." "..math.floor(e.position.x)..","..math.floor(e.position.y).." "..D[e.direction].." "..s) end
end
