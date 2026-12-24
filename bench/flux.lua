-- bench only: three hulls with endless fuel put at a point of the last leg; density of asteroids ahead of each
local F=game.forces.player
local at=tonumber(ARGS.words[1]) local make=ARGS.words[2]=="make"
if make then
 for _, p in pairs(F.platforms) do p.destroy(1) end
 F.research_all_technologies()
 for _, c in ipairs{{4,"normal"},{16,"normal"},{16,"legendary"}} do
  local N,q=c[1],c[2]
  local p=F.create_space_platform{name="f"..N..q,planet="nauvis",starter_pack="space-platform-starter-pack"} p.apply_starter_pack()
  local s=p.surface local t={} local W=N*6
  for x=-W/2-1,W/2 do for y=5,10 do t[#t+1]={name="space-platform-foundation",position={x,y}} end end s.set_tiles(t)
  for i=0,N-1 do local x=-W/2+3+i*6
   local e=s.create_entity{name="thruster",position={x,8.5},force=F,quality=q}
   for k,f in ipairs{"thruster-fuel","thruster-oxidizer"} do local z=s.create_entity{name="infinity-pipe",position={x+(k==1 and 2.5 or -2.5),8.5},force=F} z.set_infinity_pipe_filter{name=f,percentage=1,mode="exactly"} end
  end
  p.schedule={current=1,records={{station="shattered-planet",wait_conditions={{type="inactivity",compare_type="and",ticks=3600}}}}} p.paused=false
  p.space_connection="solar-system-edge-shattered-planet" p.distance=at
  rcon.print(p.name.." conn "..tostring(p.space_connection and p.space_connection.name))
 end
else
 for _,p in pairs(F.platforms) do if at then p.distance=at end
  local n,lo,hi,xl,xh={},1e9,-1e9,1e9,-1e9
  if p.surface then for _,e in pairs(p.surface.find_entities_filtered{type="asteroid"}) do local k=e.name:match("^%a+") n[k]=(n[k] or 0)+1 local y,x=e.position.y,e.position.x if y<lo then lo=y end if y>hi then hi=y end if x<xl then xl=x end if x>xh then xh=x end end end
  local h=p.surface and p.surface.find_entities_filtered{type="asteroid"}[1]
  rcon.print(p.name..string.format(" d %.4f v %.0f tiles %d thr %d hub %s y %.0f..%.0f x %.0f..%.0f ",p.distance or -1,p.speed*60,p.surface.count_tiles_filtered{name="space-platform-foundation"},p.surface.count_entities_filtered{name="thruster"},tostring(p.hub and p.hub.health),lo,hi,xl,xh)..serpent.line(n))
 end
end
