-- the spider's health and place, and who stands within 25 cells of it
local s=game.surfaces.nauvis local e=s.find_entities_filtered{name="spidertron"}[1] if not e then rcon.print("S dead") return end
local c={} for _,u in pairs(s.find_entities_filtered{force="enemy",position=e.position,radius=25}) do c[u.name]=(c[u.name] or 0)+1 end
rcon.print("S "..("%.1f"):format(game.tick/3600).." hp "..math.floor(e.health).." at "..math.floor(e.position.x)..","..math.floor(e.position.y).." "..(serpent.line(c):gsub("[^%w=,]","")))
