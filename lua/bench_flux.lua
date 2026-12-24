-- BENCH ONLY (free items): platforms of several sizes, collectors all round, to measure chunk flux at rest.
local F=game.forces.player for _,p in pairs(F.platforms) do p.destroy(0) end F=game.forces.player
for i,h in ipairs{10,25,45} do
  local p=F.create_space_platform{name="flux"..h,planet="nauvis",starter_pack="space-platform-starter-pack"} p.apply_starter_pack()
  local s=p.surface local t={}
  for x=-h,h-1 do for y=-h,h-1 do t[#t+1]={name="space-platform-foundation",position={x,y}} end end
  s.set_tiles(t)
  local q=s.create_entity{name="electric-energy-interface",position={6,6},force=F} q.power_production=1e8/60 q.electric_buffer_size=1e8 q.power_usage=0
  local n=0
  for q=-h+2,h-2,5 do for d,v in pairs{[0]={q+.5,-h+.5},[8]={q+.5,h-.5},[4]={h-.5,q+.5},[12]={-h+.5,q+.5}} do
    local e=s.create_entity{name="asteroid-collector",position=v,direction=d,force=F} if e then n=n+1 end end end
  for x=-h+6,h-6,14 do for y=-h+6,h-6,14 do s.create_entity{name="substation",position={x,y},force=F} end end
  rcon.print(h.." collectors "..n)
end
