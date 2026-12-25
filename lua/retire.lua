-- retire: the dead first reactor (no fuel, 502 degrees, no steam) ordered up by robots: reactor, exchangers, turbines, its sea pump and its pipes. The poles stay.
local s=game.surfaces.nauvis local n=0 local function up(q) q.force="player" for _,e in pairs(s.find_entities_filtered(q)) do if e.order_deconstruction("player") then n=n+1 end end end
up{name={"nuclear-reactor","heat-exchanger","steam-turbine"},area={{-20,-30},{-5,5}}} up{name="offshore-pump",position={-32.5,-32.5},radius=1} up{name="pipe",area={{-34,-33},{-6.9,-10}}} rcon.print(n.." ordered up")
