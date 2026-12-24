-- ghosts and pieces to take up in the box: name, place
local a={} for n in ARGS.words[1]:gsub("_","-"):gmatch("-?%d+") do a[#a+1]=tonumber(n) end
local s=game.surfaces.nauvis local o={}
for _,g in pairs(s.find_entities_filtered{area={{a[1],a[2]},{a[3]+1,a[4]+1}},type='entity-ghost'}) do o[#o+1]=g.ghost_name..'@'..math.floor(g.position.x)..','..math.floor(g.position.y) end
for _,g in pairs(s.find_entities_filtered{area={{a[1],a[2]},{a[3]+1,a[4]+1}},to_be_deconstructed=true}) do o[#o+1]='X '..g.name..'@'..math.floor(g.position.x)..','..math.floor(g.position.y) end
rcon.print(table.concat(o,' '))
