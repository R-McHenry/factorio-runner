-- upgrade.lua X0,Y0,X1,Y1 FROM TO [FROM TO ...]: orders what stands in the box upgraded, for robots to do
local w=ARGS.words
local a,b,c,d=w[1]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)")
local s=game.surfaces.nauvis local n=0
for i=2,#w,2 do for _,e in pairs(s.find_entities_filtered{area={{tonumber(a),tonumber(b)},{tonumber(c)+1,tonumber(d)+1}},name=w[i],force="player"}) do if e.order_upgrade{target=w[i+1],force="player"} then n=n+1 end end end
rcon.print("upgrades ordered "..n)
