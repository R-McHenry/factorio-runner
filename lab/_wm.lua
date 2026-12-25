local s=game.surfaces[1] local x0,y0,x1,y1=-170,40,2,110
rcon.print("chunks "..tostring(s.is_chunk_generated({-5,2})).." charted "..tostring(game.forces.player.is_chunk_charted(s,{-5,2})))
for y=y0,y1-2,2 do local L="" for x=x0,x1-2,2 do local a={{x,y},{x+2,y+2}} local c="."
 if s.count_tiles_filtered{area=a,collision_mask="water_tile"}>0 then c="~" 
 elseif s.count_entities_filtered{area=a,force="player"}>0 then local e=s.find_entities_filtered{area=a,force="player"}[1] c=({["transport-belt"]="b",["mining-drill"]="D",pipe="p",["pipe-to-ground"]="p",["electric-pole"]="i",["fluid-turret"]="F",["electric-turret"]="L",["ammo-turret"]="G",wall="W",roboport="R",furnace="S",["entity-ghost"]="g",inserter="h",["solar-panel"]="s"})[e.type] or "E"
 elseif s.count_entities_filtered{area=a,type="resource"}>0 then local e=s.find_entities_filtered{area=a,type="resource"}[1] c=e.name=="iron-ore" and "o" or "r"
 elseif s.count_entities_filtered{area=a,type="cliff"}>0 then c="#"
 elseif s.count_entities_filtered{area=a,type={"tree","simple-entity"}}>0 then c="t" end L=L..c end rcon.print(string.format("%4d ",y)..L) end
local net=s.find_entities_filtered{type="roboport",force="player",position={8,8},radius=3}[1].logistic_network
for _,n in pairs{"iron-chest","wooden-chest","inserter","arithmetic-combinator","constant-combinator","radar","medium-electric-pole","big-electric-pole","small-electric-pole","requester-chest","flamethrower-turret","piercing-rounds-magazine","solar-panel","burner-inserter","long-handed-inserter"} do rcon.print(n.." "..net.get_item_count(n)) end
local e=s.find_entities_filtered{type="train-stop",position={239,-45},radius=3}[1] rcon.print(tostring(s.find_logistic_network_by_position(e.position,"player")~=nil))
for _,t in pairs(s.find_entities_filtered{type="locomotive",area={{200,-150},{255,60}}}) do local cov=false for _,p in pairs(s.find_entities_filtered{type="roboport",force="player",position=t.position,radius=80}) do if math.abs(p.position.x-t.position.x)<55 and math.abs(p.position.y-t.position.y)<55 then cov=true end end rcon.print(t.position.x..","..t.position.y.." cov "..tostring(cov)) end
