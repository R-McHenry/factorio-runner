-- TEST BENCH ONLY: the station's goods and rocket parts, given
local s=game.surfaces.nauvis for _,t in pairs{"space-platform"} do game.forces.player.technologies[t].researched=true end
local c=s.create_entity{name="passive-provider-chest",position={46.5,-41.5},force="player"} or s.find_entities_filtered{name="passive-provider-chest",position={62.5,-22.5}}[1]
for _,q in pairs{{"asteroid-collector",1},{"crusher",2},{"solar-panel",3},{"space-platform-foundation",60},{"processing-unit",300},{"low-density-structure",300},{"rocket-fuel",200},{"assembling-machine-2",1},{"inserter",10},{"iron-plate",300}} do c.insert{name=q[1],count=q[2]} end
for _,p in pairs({"56,-37","50,-37"}) do local x,y=p:match("(%d+),(%-%d+)") local h=s.find_entities_filtered{name="passive-provider-chest",position={x+.5,y+.5}}[1] if h then h.insert{name="processing-unit",count=500} h.insert{name="low-density-structure",count=500} h.insert{name="rocket-fuel",count=100} end end
rcon.print("bench goods "..tostring(c.position))
s.create_entity{name="roboport",position={60,-50},force="player"} for _,p in pairs(s.find_entities_filtered{name="item-request-proxy",area={{50,-48},{59,-38}}}) do p.destroy() end
