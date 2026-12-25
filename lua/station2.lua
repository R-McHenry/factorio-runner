-- The station's second pack maker and three more panels on its west side, as ghosts.   station2.lua surface=platform-1
local s=game.surfaces[ARGS.kv.surface or "platform-1"] local F="player" local N,E,W=defines.direction.north,defines.direction.east,defines.direction.west if s.count_entities_filtered{name="assembling-machine-2"}+s.count_entities_filtered{ghost_name="assembling-machine-2"}>1 then rcon.print("Y2 laid already") return end
for _,b in pairs{{-8,-4,-6,-2},{-8,-1,-6,1},{-8,2,-6,4},{-11,-1,-9,1}} do for x=b[1],b[3] do for y=b[2],b[4] do if s.get_tile(x,y).name=="empty-space" then s.create_entity{name="tile-ghost",inner_name="space-platform-foundation",position={x+.5,y+.5},force=F} end end end end
local function g(n,x,y,d) return s.create_entity{name="entity-ghost",inner_name=n,position={x,y},direction=d,force=F} end
g("assembling-machine-2",-6.5,-2.5,N).set_recipe("space-science-pack") for _,q in pairs{{-6.5,.5},{-6.5,3.5},{-9.5,.5}} do g("solar-panel",q[1],q[2],N) end
g("inserter",-4.5,-3.5,E) g("inserter",-4.5,-1.5,W) rcon.print("Y2 laid")
