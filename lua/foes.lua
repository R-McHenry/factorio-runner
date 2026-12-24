-- reading: nests and worms by distance from the base's middle, and where the smoke reaches
local s=game.surfaces.nauvis local t={}
for _,e in pairs(s.find_entities_filtered{force="enemy",type={"unit-spawner","turret"}}) do local d=math.sqrt((e.position.x-15)^2+(e.position.y-20)^2) t[#t+1]={d,e.name,e.position.x,e.position.y,s.get_pollution(e.position)} end
table.sort(t,function(a,b) return a[1]<b[1] end) local g={} for i,x in ipairs(t) do local k=math.floor(x[3]/32)..","..math.floor(x[4]/32) if not g[k] then g[k]={x[1],x[3],x[4],0,x[5]} end g[k][4]=g[k][4]+1 end
local o={} for _,v in pairs(g) do o[#o+1]=v end table.sort(o,function(a,b) return a[1]<b[1] end) for i=1,math.min(12,#o) do rcon.print(string.format("%.0f cells off at %.0f,%.0f: %d nests and worms, smoke %.1f",o[i][1],o[i][2],o[i][3],o[i][4],o[i][5])) end
local x0,y0,x1,y1=0,0,0,0 for c in s.get_chunks() do if s.get_pollution{c.x*32+16,c.y*32+16}>1 then x0=math.min(x0,c.x) y0=math.min(y0,c.y) x1=math.max(x1,c.x) y1=math.max(y1,c.y) end end rcon.print("smoke over 1: "..x0*32 ..","..y0*32 .." to "..x1*32+32 ..","..y1*32+32)
rcon.print("units near "..#s.find_entities_filtered{force="enemy",type="unit",area={{-150,-150},{200,200}}})
local k=game.forces.player.kill_count_statistics or game.forces.player.get_kill_count_statistics(s) local out={} for n,c in pairs(k.output_counts) do out[#out+1]=n.." "..c end rcon.print("lost: "..table.concat(out,", "))
