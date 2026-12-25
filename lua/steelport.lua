-- a port beside them: they stood out of the robots reach
local s=game.surfaces.nauvis rcon.print("port "..tostring(s.can_place_entity{name="roboport",position={93,85},force="player"} and s.create_entity{name="entity-ghost",inner_name="roboport",position={93,85},force="player"}~=nil))
