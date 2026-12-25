-- The station made fit to fly, as ghosts: an ice melter, the fuel and the oxidizer plant where the south panels were, one thruster, four guns fed on two belts at the bow.
--   flight.lua surface=platform-1 step=1|2      1: the south panels are taken up and the floor goes down; 2: everything else (when the floor lies)
local s=game.surfaces[ARGS.kv.surface or "platform-1"] local F="player" local step=tonumber(ARGS.kv.step or 1) local D=defines.direction local N,E,S,W=D.north,D.east,D.south,D.west local hub=s.platform.hub
local floor={{-5,8,2,8},{-5,9,-4,11},{1,9,2,11},{-3,9,0,13},{-4,-12,3,-9},{1,-8,1,-6},{-2,-8,-2,-6}}
if ARGS.kv.step=="auto" then if s.count_entities_filtered{name="assembling-machine-2"}<2 then rcon.print("X waits for the second pack maker") return end step=(s.get_tile(-4,-12).name=="empty-space" and #s.find_entities_filtered{name="tile-ghost",position={-3.5,-11.5}}==0) and 1 or 2
  if step==2 and game.forces.player.get_item_production_statistics(game.surfaces.nauvis).get_input_count("thruster")<1 then rcon.print("X waits for the thruster") return end end
if step==1 then local n=0 for _,b in pairs(floor) do for x=b[1],b[3] do for y=b[2],b[4] do if s.get_tile(x,y).name=="empty-space" and #s.find_entities_filtered{name="tile-ghost",position={x+.5,y+.5}}==0 then s.create_entity{name="tile-ghost",inner_name="space-platform-foundation",position={x+.5,y+.5},force=F} n=n+1 end end end end
  for _,e in pairs(s.find_entities_filtered{name="solar-panel",area={{-5,5},{4,8}}}) do e.order_deconstruction(F) end rcon.print("X floor "..n) return end
if s.count_entities_filtered{name="tile-ghost"}>0 then rcon.print("X floor still lacks "..s.count_entities_filtered{name="tile-ghost"}) return end
if s.count_entities_filtered{name="thruster"}+s.count_entities_filtered{ghost_name="thruster"}>0 then rcon.print("X laid already") return end
local function g(n,x,y,d) local e=s.create_entity{name="entity-ghost",inner_name=n,position={x,y},direction=d,force=F} if not e then rcon.print("X cannot "..n.." "..x..","..y) end return e end
g("chemical-plant",-3.5,6.5,N).set_recipe("thruster-oxidizer") g("chemical-plant",-.5,6.5,S).set_recipe("ice-melting") g("chemical-plant",2.5,6.5,N).set_recipe("thruster-fuel") g("thruster",-1,11.5,N)
for _,q in pairs{{-5,4},{0,4},{1,4},{1,8},{2,8},{2,9},{2,10},{2,11},{1,11},{-5,8},{-5,9},{-5,10},{-5,11},{-4,11}} do g("pipe",q[1]+.5,q[2]+.5,N) end
g("pipe-to-ground",-.5,4.5,E) g("pipe-to-ground",-3.5,4.5,W)
g("inserter",-2.5,4.5,N) g("inserter",-1.5,4.5,N) g("inserter",2.5,4.5,N)
for i,x in pairs{1,-2} do local h=g("inserter",x+.5,-4.5,S) h.use_filters=true h.set_filter(1,ARGS.kv.round or "piercing-rounds-magazine") for y=-6,-8,-1 do g("transport-belt",x+.5,y+.5,N) end end
for x=1,3 do g("transport-belt",x+.5,-8.5,E) end for x=-2,-4,-1 do g("transport-belt",x+.5,-8.5,W) end
for _,q in pairs{{-3,-3},{-2,-1},{1,1},{3,3}} do g("inserter",q[1]+.5,-9.5,S) g("gun-turret",q[2],-11,N) end rcon.print("X laid, ghosts "..s.count_entities_filtered{name="entity-ghost"})
