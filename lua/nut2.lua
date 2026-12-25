local s=game.surfaces.gleba local g=s.create_entity{name="entity-ghost",inner_name="biochamber",position={25.5,23.5},recipe="nutrients-from-bioflux",force="player"} rcon.print(tostring(g~=nil))
