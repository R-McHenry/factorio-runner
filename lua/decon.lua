-- decon X0,Y0,X1,Y1 [NAME ...]: orders out our own pieces in a box (last cell included), the poles left standing; with names, only those.
local x0, y0, x1, y1 = ARGS.words[1]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)")
local only = {} local any = false
for i = 2, #ARGS.words do only[ARGS.words[i]] = true any = true end
local n = 0
for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{area = {{tonumber(x0), tonumber(y0)}, {x1 + 1, y1 + 1}}, force = "player"}) do
  if (any and only[e.name]) or (not any and e.type ~= "electric-pole" and e.type ~= "spider-leg" and e.type ~= "spider-vehicle" and not e.type:find("robot")) then
    if e.type == "entity-ghost" then e.destroy() else e.order_deconstruction("player") end n = n + 1 end
end
rcon.print(n .. " ordered out")
