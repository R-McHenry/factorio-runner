-- bench only: a coarse map of a seed: one character for 8x8 cells
local seed,x0,y0,x1,y1,c=tonumber(ARGS.words[1]),tonumber(ARGS.words[2]),tonumber(ARGS.words[3]),tonumber(ARGS.words[4]),tonumber(ARGS.words[5]),8
local g=game.surfaces.gleba.map_gen_settings g.seed=seed local s=game.surfaces["m"..seed] or game.create_surface("m"..seed,g)
for x=math.floor(x0/32),math.floor(x1/32) do for y=math.floor(y0/32),math.floor(y1/32) do s.request_to_generate_chunks({x*32+16,y*32+16},0) end end s.force_generate_chunk_requests()
local o={}
for y=y0,y1-1,c do local l={} for x=x0,x1-1,c do local a={{x,y},{x+c,y+c}} local n=function(q) return s.count_tiles_filtered{name=q,area=a} end
 local e=function(q) return s.count_entities_filtered{name=q,area=a} end local ch="."
 local wet=n{"wetland-yumako","wetland-jellynut","wetland-blue-slime","wetland-light-green-slime","wetland-green-slime","wetland-light-dead-skin","wetland-dead-skin","wetland-pink-tentacle","wetland-red-tentacle"}
 if n"gleba-deep-lake">20 then ch="~" elseif n"natural-yumako-soil">15 then ch="Y" elseif n"natural-jellynut-soil">15 then ch="J" elseif n"wetland-yumako">30 then ch="y" elseif n"wetland-jellynut">30 then ch="j" elseif wet>20 then ch="w" elseif s.count_entities_filtered{type="cliff",area=a}>0 then ch="^" end
 if e"stone">3 then ch="S" elseif e"iron-stromatolite">0 then ch="i" elseif e"copper-stromatolite">0 then ch="c" elseif s.count_entities_filtered{type="unit-spawner",area=a}>0 then ch="N" end
 l[#l+1]=ch end o[#o+1]=string.format("%5d ",y)..table.concat(l) end
rcon.print("x from "..x0.."\n"..table.concat(o,"\n"))
