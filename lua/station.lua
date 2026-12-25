-- The little space station, laid as ghosts round a new hub (a player's blueprint hand): floor, one collector, two crushers, the pack maker, panels.
--   station.lua surface=platform-1        everything goes through the hold; a hand stops when ten chunks of its kind lie there
local s=game.surfaces[ARGS.kv.surface or "platform-1"] if not s then rcon.print("Y no platform yet") return end local F="player" local hub=s.platform.hub local E,N,S,W=defines.direction.east,defines.direction.north,defines.direction.south,defines.direction.west
if s.count_entities_filtered{name="entity-ghost"}>0 or s.count_entities_filtered{name="asteroid-collector"}>0 then rcon.print("Y laid already") return end
local boxes={{5,-1,7,1},{-4,-8,-3,-6},{-1,-8,0,-6},{2,-8,4,-6},{-5,5,-3,7},{-2,5,0,7},{1,5,3,7}} local n=0
for _,b in pairs(boxes) do for x=b[1],b[3] do for y=b[2],b[4] do if s.get_tile(x,y).name=="empty-space" then s.create_entity{name="tile-ghost",inner_name="space-platform-foundation",position={x+.5,y+.5},force=F} n=n+1 end end end end
local function g(name,x,y,d,a) local t={name="entity-ghost",inner_name=name,position={x,y},direction=d,force=F} for k,v in pairs(a or {}) do t[k]=v end return s.create_entity(t) end
local col=g("asteroid-collector",6.5,.5,E) pcall(function() col.set_filter(1,"carbonic-asteroid-chunk") col.set_filter(2,"oxide-asteroid-chunk") end)
local c1=g("crusher",-3,-6.5,N) c1.set_recipe("carbonic-asteroid-crushing") local c2=g("crusher",0,-6.5,N) c2.set_recipe("oxide-asteroid-crushing") local am=g("assembling-machine-2",3.5,-6.5,N) pcall(function() am.set_recipe("space-science-pack") end)
for i=0,2 do g("solar-panel",-3.5+3*i,6.5,N) end
local id=defines.wire_connector_id.circuit_green local hc=hub.get_wire_connector(id,true)
local function hand(x,y,d,f,lim) local h=g("inserter",x+.5,y+.5,d) if f then h.use_filters=true h.set_filter(1,f) end
  if lim then h.get_wire_connector(id,true).connect_to(hc,false) local b=h.get_or_create_control_behavior() b.circuit_enable_disable=true b.circuit_condition={first_signal={type="item",name=f},comparator="<",constant=lim} end return h end
hand(4,-1,E,"carbonic-asteroid-chunk",10) hand(4,1,E,"oxide-asteroid-chunk",10)          -- from the collector into the hold
hand(-4,-5,S,"carbonic-asteroid-chunk") hand(-3,-5,N) hand(-1,-5,S,"oxide-asteroid-chunk") hand(0,-5,N) hand(2,-5,S) hand(3,-5,N)
rcon.print("Y floor "..n.." laid; ghosts "..s.count_entities_filtered{name="entity-ghost"})
