-- floor ghosts under station: surface=NAME
local s = game.surfaces[ARGS.kv.surface] local n = 0
for y, r in pairs({[-10]={-4,-3,-2,-1,0,1},[-9]={-4,-3,-2,-1,0,1,5,6,7},[-8]={-5,-4,-3,-2,-1,0,1,2,5,6,7},[-7]={-4,-3,-2,-1,0,1,5,6,7},[-6]={-4,-3,-2,-1,0,1,6},[-5]={-4,-3,-2,-1,0,1,4,6,7},[-4]={6,7,8},[-3]={6,7},[-2]={6,8,13,15},[-1]={5,6,7,9,10,11,13,14,16,17,18},[0]={4,5,6,7,8,9,10,11,12,13,14,15,16,17,18},[1]={5,6,7,9,10,11,13,14,16,17,18},[2]={4,6,8},[3]={6,7},[4]={-4,-3,-2,-1,0,1,6,7,8},[5]={-4,-3,-2,-1,0,1,6,7},[6]={-4,-3,-2,-1,0,1,4,6},[7]={-5,-4,-3,-2,-1,0,1,2,5,6,7},[8]={-4,-3,-2,-1,0,1,5,6,7},[9]={-4,-3,-2,-1,0,1,5,6,7}}) do for _, x in pairs(r) do local t = s.get_tile(x, y)
if t.name == "empty-space" and not s.find_entity("tile-ghost", {x + 0.5, y + 0.5}) then s.create_entity{name = "tile-ghost", inner_name = "space-platform-foundation", position = {x + 0.5, y + 0.5}, force = "player"} n = n + 1 end end end
rcon.print("floor ghosts " .. n)
