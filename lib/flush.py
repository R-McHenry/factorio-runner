"""The seed's light-oil tanks emptied with the flush order (a player's own button): full of light oil the refinery stops, and with it lubricant and robots."""
from g import *; g=main()
print(g.lua("""local s=game.surfaces.nauvis local n=0 for _,e in pairs(s.find_entities_filtered{name='storage-tank',area={{-60,-100},{80,60}}}) do local c=e.get_fluid_contents() for f,a in pairs(c) do rcon.print(e.position.x..','..e.position.y..' '..f..' '..math.floor(a)) if f=='light-oil' or f=='petroleum-gas' and a>24000 then n=n+a e.clear_fluid_inside() end end end rcon.print('flushed '..math.floor(n))"""))
