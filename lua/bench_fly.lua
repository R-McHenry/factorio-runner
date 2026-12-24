-- BENCH ONLY (free): platforms in flight to and fro, collectors in front and on the sides, guns fed for ever: what a flight gathers.
local F=game.forces.player for _,p in pairs(F.platforms) do p.destroy(0) end F.research_all_technologies()
for n,_ in pairs(game.planets) do F.unlock_space_location(n) end F.unlock_space_platforms()
for i,to in ipairs{"vulcanus","gleba"} do
 local p=F.create_space_platform{name="fly-"..to,planet="nauvis",starter_pack="space-platform-starter-pack"} p.apply_starter_pack() local s=p.surface local t={}
 for x=-20,19 do for y=-30,29 do t[#t+1]={name="space-platform-foundation",position={x,y}} end end s.set_tiles(t)
 local q=s.create_entity{name="electric-energy-interface",position={6,6},force=F} q.power_production=1e9/60 q.electric_buffer_size=1e9 q.power_usage=0
 for x=-14,14,14 do for y=-24,24,14 do s.create_entity{name="substation",position={x,y},force=F} end end
 for x=-18,17,5 do s.create_entity{name="asteroid-collector",position={x+.5,-29.5},direction=0,force=F} end
 for y=-20,20,8 do s.create_entity{name="asteroid-collector",position={-19.5,y+.5},direction=12,force=F} s.create_entity{name="asteroid-collector",position={19.5,y+.5},direction=4,force=F} end
 local g=0 for x=-20,18,3 do for _,y in pairs{-26,-22} do local e=s.create_entity{name="gun-turret",position={x+1,y},force=F} if e then e.insert{name="piercing-rounds-magazine",count=200} g=g+1 end end end
 for y=-18,26,4 do for _,x in pairs{-16,16} do local e=s.create_entity{name="gun-turret",position={x,y},force=F} if e then e.insert{name="piercing-rounds-magazine",count=200} g=g+1 end end end
 for _,x in pairs{-15,-9,-3,3,9,15} do local e=s.create_entity{name="thruster",position={x,27.5},force=F} if e then for k,f in pairs{"thruster-fuel","thruster-oxidizer"} do local ip=s.create_entity{name="infinity-pipe",position={x+(k==1 and 2.5 or -2.5),27.5},force=F} if ip then ip.set_infinity_pipe_filter{name=f,percentage=1,mode="exactly"} end end end end
 local a=function(w) return {station=w,wait_conditions={{type="time",compare_type="and",ticks=60}}} end p.schedule={current=1,records={a(to),a("nauvis")}} p.paused=false
 rcon.print(p.name.." guns "..g.." thrusters "..s.count_entities_filtered{name="thruster"}.." collectors "..s.count_entities_filtered{name="asteroid-collector"}.." weight "..p.weight) end
