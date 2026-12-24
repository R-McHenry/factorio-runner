-- BENCH ONLY (free): every floor ghost of a surface laid. ARGS surface
local s=game.surfaces[ARGS.words[1]] local t={} for _,g in pairs(s.find_entities_filtered{type='tile-ghost'}) do t[#t+1]={name=g.ghost_name,position={math.floor(g.position.x),math.floor(g.position.y)}} end s.set_tiles(t) rcon.print(#t..' laid')
