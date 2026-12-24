-- A player's build hand: N ghosts of gun turrets, each asking for its rounds, on the free cells nearest X,Y (steps of 2). Robots bring everything from stock.
--   stand.lua at=X,Y n=8 rounds=10 [round=firearm-magazine] [name=gun-turret] [gap=0]
local kv,F,s=ARGS.kv,game.forces.player,game.surfaces.nauvis
local X,Y=kv.at:match("(-?%d+),(-?%d+)") X,Y=tonumber(X),tonumber(Y) local n,step=tonumber(kv.n or 8),2+tonumber(kv.gap or 0) local name=kv.name or "gun-turret"
local c={} for i=-8,8 do for j=-8,8 do c[#c+1]={X+i*step,Y+j*step,i*i+j*j} end end table.sort(c,function(a,b) if a[3]~=b[3] then return a[3]<b[3] end if a[1]~=b[1] then return a[1]<b[1] end return a[2]<b[2] end)
local done=0
for _,p in ipairs(c) do if done>=n then break end
  if s.count_entities_filtered{area={{p[1]-1,p[2]-1},{p[1]+1,p[2]+1}},type={"entity-ghost"}}==0 and s.can_place_entity{name=name,position={p[1],p[2]},force=F,build_check_type=defines.build_check_type.manual_ghost,forced=true} then
    for _,t in pairs(s.find_entities_filtered{area={{p[1]-1,p[2]-1},{p[1]+1,p[2]+1}},type={"tree","simple-entity"}}) do t.order_deconstruction(F) end
    local g=s.create_entity{name="entity-ghost",inner_name=name,position={p[1],p[2]},force=F,expires=false}
    if g then done=done+1 if name=="gun-turret" then g.insert_plan={{id={name=kv.round or "firearm-magazine"},items={in_inventory={{inventory=1,stack=0,count=tonumber(kv.rounds or 10)}}}}} end end end end
rcon.print(done.." "..name.." ordered round "..X..","..Y)
