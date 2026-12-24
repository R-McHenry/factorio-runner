-- a belt cell ordered up with what rides on it (a player's deconstruct order); ARGS x= y= again=yes lays its ghost back (d=direction)
local k=ARGS.kv local s,f=game.surfaces.nauvis,game.forces.player local p={tonumber(k.x)+.5,tonumber(k.y)+.5}
if k.again then rcon.print(tostring(s.create_entity{name='entity-ghost',inner_name='transport-belt',position=p,direction=tonumber(k.d),force=f}~=nil)) return end
local e=s.find_entity('transport-belt',p) rcon.print(e and tostring(e.order_deconstruction(f)) or 'none')
