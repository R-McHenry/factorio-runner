-- chunks.lua X0,Y0,X1,Y1: has the map made where a paste is to go (a paste over chunks not made yet is refused), and charts it
local a,b,c,d=ARGS.words[1]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)")
local s=game.surfaces.nauvis
for x=math.floor(a/32),math.floor(c/32) do for y=math.floor(b/32),math.floor(d/32) do s.request_to_generate_chunks({x*32+16,y*32+16},0) end end
s.force_generate_chunk_requests() game.forces.player.chart(s,{{tonumber(a),tonumber(b)},{tonumber(c),tonumber(d)}}) rcon.print("made")
