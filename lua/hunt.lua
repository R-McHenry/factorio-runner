-- The spider's hunt, one step of it: stand off at the edge of its rockets' range from the nearest nest, lead the swarm that comes back home
-- into the guns, mend and reload there, go again.   hunt.lua box=x0,y0,x1,y1 home=x,y via=x,y [low=1500 ammo=60 foes=10]
-- Its state is the spider's colour (red: going home), so nothing is kept in the save.
local kv,s,F=ARGS.kv,game.surfaces.nauvis,game.forces.player
local function nums(t) local o={} for w in tostring(t):gmatch("[%-%d%.]+") do o[#o+1]=tonumber(w) end return o end
local e=s.find_entities_filtered{name="spidertron"}[1] if not e then rcon.print("H dead") return end
local b,h,v=nums(kv.box),nums(kv.home),nums(kv.via) local p=e.position
local function d(a,x,y) return ((a.x-x)^2+(a.y-y)^2)^0.5 end
local ammo=0 for _,i in pairs(e.get_inventory(defines.inventory.spider_ammo).get_contents()) do ammo=ammo+i.count end
local foes=#s.find_entities_filtered{force="enemy",type="unit",position=p,radius=24}
local near=#s.find_entities_filtered{force="enemy",type="unit",position=p,radius=45}
local back=e.color and e.color.r>0.9 and e.color.g<0.1 local home=d(p,h[1],h[2])<6
local function go(...) e.autopilot_destination=nil for _,q in ipairs{...} do e.add_autopilot_destination{x=q[1],y=q[2]} end end
local low,min=tonumber(kv.low or 1500),tonumber(kv.ammo or 30)
local function hot(w) e.vehicle_automatic_targeting_parameters={auto_target_without_gunner=w,auto_target_with_gunner=w} end
local function say(w) rcon.print("H "..("%.2f"):format(game.tick/3600).." hp "..math.floor(e.health).." ammo "..ammo.." foes "..foes.."/"..near.." at "..math.floor(p.x)..","..math.floor(p.y).." "..w) end
hot(not back and p.x<v[1]+8)          -- at home the guns do it: its rockets are for the nests
if back then
  if home and near==0 and e.health>=tonumber(kv.fit or 2700) and ammo>=tonumber(kv.full or 70) then e.color={r=0,g=0.8,b=0.2} go({v[1],v[2]}) say("out") else if not home and #e.autopilot_destinations==0 then go({h[1],h[2]}) end say("resting") end return end
if e.health<low or ammo<min or foes>=tonumber(kv.foes or 25) then e.color={r=1,g=0,b=0} if p.x<v[1]-4 then go({v[1],v[2]},{h[1],h[2]}) else go({h[1],h[2]}) end say("home") return end
if #e.autopilot_destinations>0 then say("walking") return end
if d(p,h[1],h[2])<30 then go({v[1],v[2]}) say("out") return end
local nests=s.find_entities_filtered{type={"unit-spawner","turret"},force="enemy",area={{b[1],b[2]},{b[3],b[4]}}}
if #nests==0 then say("CLEAR") go({v[1],v[2]},{h[1],h[2]}) e.color={r=1,g=0,b=0} return end
local best,bd for _,n in pairs(nests) do local q=d(p,n.position.x,n.position.y) if not bd or q<bd then best,bd=n,q end end
if bd<35 then say("fires at "..best.name) return end
-- the spot 33 from the target, out of the reach of as many others as can be
local spot,cost for a=0,350,10 do local x,y=best.position.x+33*math.cos(math.rad(a)),best.position.y+33*math.sin(math.rad(a)) local c=d(p,x,y)*0.5
  for _,n in pairs(nests) do local q=d(n.position,x,y) local r=n.name=="medium-worm-turret" and 32 or n.name=="small-worm-turret" and 27 or 32 if q<r then c=c+(r-q)*4+10 end end
  if s.get_tile(x,y).valid and (not cost or c<cost) then spot,cost={x,y},c end end
go(spot) say("to "..best.name.." "..math.floor(best.position.x)..","..math.floor(best.position.y).." by "..math.floor(spot[1])..","..math.floor(spot[2]).." of "..#nests)
