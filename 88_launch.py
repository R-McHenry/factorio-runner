"""Step 88 (284h): the first launch from Vulcanus: the platform 'Forge' in orbit over Vulcanus. The silo asks for the starter pack by its transitional request. 88_launch.py GAME"""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from vulcan import *; g = Game(sys.argv[1]); know(g); g.studies = False
SI = f"{V}.find_entities_filtered{{name='rocket-silo',force=F}}[1]" if 'V' in globals() else "game.surfaces.vulcanus.find_entities_filtered{name='rocket-silo',force=F}[1]"
n = g.lua("local n=0 for _,p in pairs(F.platforms) do if p.name=='Forge' then n=n+1 end end rcon.print(n)")
if n.strip() == "0": print(g.lua("local p=F.create_space_platform{name='Forge',planet='vulcanus',starter_pack='space-platform-starter-pack'} rcon.print(p and p.name or 'none')"))
UP = "(function() for _,p in pairs(F.platforms) do if p.name=='Forge' and p.surface and p.hub then return true end end return false end)()"
print(g.until(UP, 900, 5, "starter up"), g.clock())
print(g.lua(f"local e={SI} rcon.print(e.rocket_parts..' status '..e.rocket_silo_status) for _,p in pairs(F.platforms) do rcon.print(p.name..' state '..p.state..' '..(p.space_location and p.space_location.name or '-')..' hub '..tostring(p.hub~=nil)) end"))
