-- bench only: a bare hull with endless rounds, power and fuel, put at a point of the last leg. What does it take to hold?
-- words: KEY=VALUE. at=0..1 w=WIDTH thr=N q=QUALITY(thrusters) rq=QUALITY(railguns) guns=N(gun turrets) las=N side=N dmg=L spd=L name=NAME fresh=1 fuel=0..1
local kv,F=ARGS.kv,game.forces.player
local function n(k,d) return tonumber(kv[k] or d) end
if kv.fresh then for _,p in pairs(F.platforms) do p.destroy(1) end end
F.research_all_technologies()
F.technologies["railgun-damage-1"].level=n("dmg",1)+1 F.technologies["railgun-shooting-speed-1"].level=n("spd",0)+1
local W,H=n("w",30),n("h",12)
local p=F.create_space_platform{name=kv.name or "rig",planet="nauvis",starter_pack="space-platform-starter-pack"} p.apply_starter_pack()
local s=p.surface
local x0,x1=-math.floor(W/2),math.ceil(W/2)-1
local FY=-H-5   -- the first row of floor
local t={} for x=x0,x1 do for y=FY,14 do if y<-5 or y>4 or math.abs(x)<=5 or (n("hollow",0)==0) then t[#t+1]={name="space-platform-foundation",position={x,y}} end end end
s.set_tiles(t)
local refused={}
local function make(name,x,y,d,q) local e=s.create_entity{name=name,position={x,y},direction=d or 0,force=F,quality=q or "normal"} if not e then refused[name]=(refused[name] or 0)+1 end return e end
local ROCK={"metallic","carbonic","oxide","promethium"}
local function aim(e,sizes) local i=1 for _,z in ipairs(sizes) do for _,k in ipairs(ROCK) do e.set_priority_target(i,z.."-"..k.."-asteroid") i=i+1 end end e.ignore_unprioritised_targets=true end
local function chest(x,y,item) local c=make("infinity-chest",x,y) if c then c.set_infinity_container_filter(1,{name=item,count=200,mode="at-least"}) end end
local rails=math.floor(W/3) local cx=x0+(W-rails*3)/2
for i=0,rails-1 do local x=math.floor(cx)+i*3+1.5 local e=make("railgun-turret",x,FY+2.5,0,kv.rq) if e and kv.aim then aim(e,{"huge","big","medium"}) end
  make("bulk-inserter",x,FY+5.5,8) chest(x,FY+6.5,"railgun-ammo") end
for i=0,n("guns",0)-1 do local x=math.floor(x0+1+i*2) local e=make("gun-turret",x+(0),FY+9,0,kv.gq) if e then aim(e,{"small","medium"}) end make("inserter",x-0.5,FY+10.5,8) chest(x-0.5,FY+11.5,kv.mag or "piercing-rounds-magazine") end
for i=0,n("las",0)-1 do local x=x0+1+i*2 local e=make("laser-turret",x,FY+9,0,kv.gq) if e then aim(e,{"small","medium"}) end end
for i=0,n("side",0)-1 do for k,X in ipairs{x0+2.5,x1+1-2.5} do local y=FY+14.5+i*3 local e=make("railgun-turret",X,y,k==1 and 12 or 4,kv.rq) make("bulk-inserter",X+(k==1 and 3 or -3),y,k==1 and 4 or 12) chest(X+(k==1 and 4 or -4),y,"railgun-ammo") end end
local e=make("electric-energy-interface",8,-7) if e then e.power_production=1e9 e.electric_buffer_size=1e10 e.energy=1e10 end
for x=x0+1,x1,6 do make("medium-electric-pole",x+0.5,FY+7.5) make("medium-electric-pole",x+0.5,2.5) end make("substation",-6,-6) make("substation",7,-4)
local T=n("thr",4)
for i=0,T-1 do local x=math.floor(x0+(i+0.5)*W/T) local e=make("thruster",x,12.5,0,kv.q)
 for k,f in ipairs{"thruster-fuel","thruster-oxidizer"} do local z=make("infinity-pipe",x+(k==1 and 2.5 or -2.5),12.5) if z then z.set_infinity_pipe_filter{name=f,percentage=n("fuel",1),mode="exactly"} end end end
p.hub.get_inventory(1).insert{name="space-platform-foundation",count=1000} p.hub.get_inventory(1).insert{name="repair-pack",count=200}
p.schedule={current=1,records={{station="shattered-planet",wait_conditions={{type="inactivity",compare_type="and",ticks=3600}}}}} p.paused=false
p.space_connection="solar-system-edge-shattered-planet" p.distance=n("at",0.5)
rcon.print(p.name.." rails "..rails.." tiles "..s.count_tiles_filtered{name="space-platform-foundation"}.." thr "..s.count_entities_filtered{name="thruster"}.." refused "..serpent.line(refused).." rspd "..F.get_gun_speed_modifier("railgun").." rdmg "..F.get_ammo_damage_modifier("railgun"))
