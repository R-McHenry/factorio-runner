-- bench only: hulls that differ in tiles and thrusters, endless fluid, no asteroids; what speed does each settle at?
local F=game.forces.player
for _, p in pairs(F.platforms) do p.destroy(1) end
F.research_all_technologies()
for _, c in ipairs{{1,"normal",0},{4,"normal",0},{16,"normal",0},{16,"legendary",0},{16,"normal",3000}} do
 local N,q,extra=c[1],c[2],c[3]
 local p=F.create_space_platform{name="t"..N..q..extra,planet="aquilo",starter_pack="space-platform-starter-pack"} p.apply_starter_pack()
 local s=p.surface
 local t={}
 local W=math.max(N*4+4,10)
 for x=-W/2-1,W/2 do for y=5,10 do t[#t+1]={name="space-platform-foundation",position={x,y}} end end
 for i=1,extra do t[#t+1]={name="space-platform-foundation",position={(i%60)-30,-6-math.floor(i/60)}} end
 s.set_tiles(t)
 local ok=0
 for i=0,N-1 do local x=-W/2+4+i*4
  local e=s.create_entity{name="thruster",position={x,8.5},force=F,quality=q} if e then ok=ok+1 end
 end
 for _,e in pairs(s.find_entities_filtered{name="thruster"}) do e.insert_fluid{name="thruster-fuel",amount=1000} e.insert_fluid{name="thruster-oxidizer",amount=1000} end
 p.schedule={current=1,records={{station="solar-system-edge",wait_conditions={{type="inactivity",compare_type="and",ticks=3600}}}}} p.paused=false
 rcon.print(p.name.." "..ok.." tiles "..s.count_tiles_filtered{name="space-platform-foundation"}.." w "..p.weight)
end
